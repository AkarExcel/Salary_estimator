# -*- coding: utf-8 -*-
"""
Created on Mon July 6 15:39:46 2026

@author: akarexcel
"""

import glassdoor_scraper as gs


path = r"chromedriver.exe"

df = gs.get_jobs('https://www.glassdoor.com/Job/remote-us-data-analyst-jobs-SRCH_IL.0,9_IS11047_KO10,22.htm', 5, False, path, 20)



df.to_csv("glassdoor_jobs.csv", index=False)


