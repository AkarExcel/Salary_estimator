
# -*- coding: utf-8 -*-
"""
Created on Mon Sep 11 13:47:59 2026

@author: akarexcel
"""

from selenium.common.exceptions import NoSuchElementException, ElementClickInterceptedException
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
import time
import pandas as pd

def safe_find_text(driver_or_element, css_selectors, default=-1):
    for selector in css_selectors:
        try:
            element = driver_or_element.find_element(By.CSS_SELECTOR, selector)
            if element.text:
                return element.text.strip()
        except NoSuchElementException:
            continue
    return default

def get_jobs(keyword, num_jobs, verbose, path, slp_time):
    
    '''Gathers jobs as a dataframe, scraped from Glassdoor'''
    
    #Initializing the webdriver
    options = webdriver.ChromeOptions()
    
    #Uncomment the line below if you'd like to scrape without a new Chrome window every time.
    #options.add_argument('headless')
    
    #Change the path to where chromedriver is in your home folder.
    if path and path not in ("chromedriver.exe", "chromedriver"):
        service = Service(path)
        driver = webdriver.Chrome(service=service, options=options)
    else:
        driver = webdriver.Chrome(options=options)
    driver.set_window_size(1120, 1000)

    # Check if the keyword itself is a direct URL
    if keyword.startswith("http://") or keyword.startswith("https://"):
        url = keyword
    else:
        url = 'https://www.glassdoor.com/Job/jobs.htm?sc.keyword="' + keyword + '"&locT=C&locId=1147401&locKeyword=San%20Francisco,%20CA&jobType=all&fromAge=-1&minSalary=0&includeNoSalaryJobs=true&radius=100&cityId=-1&minRating=0.0&industryId=-1&sgocId=-1&seniorityType=all&companyId=-1&employerSizes=0&applicationType=0&remoteWorkType=0'
    
    driver.get(url)
    jobs = []

    while len(jobs) < num_jobs:  #If true, should be still looking for new jobs.

        #Let the page load. Change this number based on your internet speed.
        time.sleep(slp_time)

        #Test for the "Sign Up" prompt and get rid of it.
        try:
            close_btn = driver.find_element(By.CSS_SELECTOR, 'button[class*="CloseButton"], [class*="close"], [aria-label="Close"]')
            close_btn.click()
            time.sleep(0.5)
        except Exception:
            pass

        #Going through each job in this page
        try:
            job_buttons = driver.find_elements(By.CSS_SELECTOR, 'li[class*="JobsList_jobListItem"]')
        except NoSuchElementException:
            print("No job buttons found")
            break

        if not job_buttons:
            print("No job listings found on this page.")
            break

        for job_button in job_buttons:  

            print("Progress: {}".format("" + str(len(jobs)) + "/" + str(num_jobs)))
            if len(jobs) >= num_jobs:
                break
            
            try:
                # Scroll to element to click it safely
                driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", job_button)
                time.sleep(0.5)
                job_button.click()
            except Exception:
                try:
                    driver.execute_script("arguments[0].click();", job_button)
                except Exception as e:
                    print(f"Could not click job button: {e}")
                    continue
            
            time.sleep(1.5)
            
            # Try to close sign up modal if it appears after clicking a job
            try:
                close_btn = driver.find_element(By.CSS_SELECTOR, 'button[class*="CloseButton"]')
                close_btn.click()
                time.sleep(0.5)
            except Exception:
                pass

            # Extract job details from the active right-hand details container
            # Fallback selectors are used to remain robust against minor class changes.
            try:
                details_container = driver.find_element(By.CSS_SELECTOR, 'div[class*="TwoColumnLayout_jobDetailsContainer"]')
            except NoSuchElementException:
                # Fallback to general driver if container isn't found
                details_container = driver

            company_name = safe_find_text(details_container, [
                '[class*="EmployerProfile_profileContainer"] h4',
                '[class*="EmployerProfile_"] h4',
                'h4'
            ], default=-1)

            location = safe_find_text(details_container, [
                '[class*="JobDetails_location"]',
                '[class*="jobDetailsHeader"] div:nth-child(2)',
                'div[data-test="location"]'
            ], default=-1)

            job_title = safe_find_text(details_container, [
                'h1',
                '[class*="JobDetails_jobTitle"]',
                '[class*="jobTitle"]'
            ], default=-1)

            job_description = safe_find_text(details_container, [
                '[class*="JobDetails_jobDescription"]',
                '[id="JobDescriptionContainer"]',
                '[class*="jobDescriptionContent"]'
            ], default=-1)

            salary_estimate = safe_find_text(details_container, [
                '[class*="JobDetails_salary"]',
                '[class*="salary"]',
                '[class*="SalaryEstimate"]'
            ], default=-1)

            rating = safe_find_text(details_container, [
                '[class*="rating-single-star_RatingSingleStarContainer"] span',
                '[role="meter"] span',
                '[class*="RatingSingleStarContainer"]'
            ], default=-1)

            # Extract Company Overview parameters if present
            size = safe_find_text(details_container, ['[class*="JobDetails_overviewContainer"] li:nth-child(1) span:nth-child(2)'], default=-1)
            founded = safe_find_text(details_container, ['[class*="JobDetails_overviewContainer"] li:nth-child(2) span:nth-child(2)'], default=-1)
            type_of_ownership = safe_find_text(details_container, ['[class*="JobDetails_overviewContainer"] li:nth-child(3) span:nth-child(2)'], default=-1)
            industry = safe_find_text(details_container, ['[class*="JobDetails_overviewContainer"] li:nth-child(4) span:nth-child(2)'], default=-1)
            sector = safe_find_text(details_container, ['[class*="JobDetails_overviewContainer"] li:nth-child(5) span:nth-child(2)'], default=-1)
            revenue = safe_find_text(details_container, ['[class*="JobDetails_overviewContainer"] li:nth-child(6) span:nth-child(2)'], default=-1)

            jobs.append({
                "Job Title" : job_title,
                "Salary Estimate" : salary_estimate,
                "Job Description" : job_description,
                "Rating" : rating,
                "Company Name" : company_name,
                "Location" : location,
                "Size" : size,
                "Founded" : founded,
                "Type of ownership" : type_of_ownership,
                "Industry" : industry,
                "Sector" : sector,
                "Revenue" : revenue,
            })

            if verbose:
                print(f"Job Title: {job_title}")
                print(f"Salary Estimate: {salary_estimate}")
                print(f"Rating: {rating}")
                print(f"Company Name: {company_name}")
                print(f"Location: {location}")
                print("-" * 40)

        # Attempt to load more jobs / paginate
        try:
            show_more_btn = driver.find_element(By.CSS_SELECTOR, 'button[data-test="load-more"], button[class*="JobsList_button"]')
            driver.execute_script("arguments[0].scrollIntoView(true);", show_more_btn)
            time.sleep(1)
            show_more_btn.click()
        except NoSuchElementException:
            # Fallback scroll or stop if no button
            print("No show more button found. Scroll down fallback.")
            driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
            time.sleep(2)
            # Check if job count changed, otherwise break
            break

    return pd.DataFrame(jobs)  #This line converts the dictionary object into a pandas DataFrame.