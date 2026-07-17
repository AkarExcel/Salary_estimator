# Data Science Salary Estimator

A machine learning web application that predicts the expected salary for Data Science roles based on job and company characteristics.

This project demonstrates an end-to-end Data Science workflow, from data preprocessing and feature engineering to model training, evaluation, and deployment using Streamlit.

---

## Project Overview

Salary information is one of the most important factors for job seekers, yet estimating a realistic salary can be difficult because it depends on multiple variables.

This project uses Machine Learning to estimate the average salary of a Data Science role based on features such as:

* Company rating
* Company size
* Revenue
* Industry
* Sector
* Company age
* Job title
* Seniority level
* Job location
* Required technical skills (Python, Excel, Spark, AWS)
* Job description length

The final application allows users to enter these details and receive an estimated salary prediction.

---

## Objectives

* Build a machine learning regression model for salary prediction.
* Compare multiple regression algorithms.
* Apply feature engineering and preprocessing techniques.
* Deploy the trained model as an interactive web application.

---

## Dataset

The original plan was to scrape job postings from Glassdoor.

Due to Glassdoor's anti-bot protections (CAPTCHA and dynamic HTML elements), a similar Glassdoor dataset from Kaggle was used instead.

Final dataset size:

**742 job listings**

---

## Data Cleaning

The following preprocessing steps were performed:

* Converted salary ranges into average salaries.
* Calculated company age from founding year.
* Standardized company names and locations.
* Created binary features indicating whether a job description mentioned:

  * Python
  * Excel
  * Spark
  * AWS
* Calculated job description length.
* Removed or imputed missing values.

---

## Feature Engineering

Features were grouped according to their data type.

### Numerical Features

* Rating
* Company Age
* Job Description Length

These were normalized before training.

### Binary Features

* Python
* Excel
* Spark
* AWS

### Nominal Categorical Features

* Type of Ownership
* Industry
* Sector
* Company
* Job State
* Simplified Job Title
* Seniority

These were encoded using **OneHotEncoder**.

### Ordinal Features

* Company Size
* Revenue

These were encoded using **OrdinalEncoder** because they have an inherent order.

A **ColumnTransformer** was used to apply all preprocessing steps within a single pipeline.

---

## Models Tested

Several regression models were evaluated during development.

* Linear Regression
* Lasso Regression
* Random Forest Regressor
* XGBoost Regressor
* LightGBM Regressor

Random Forest Regressor consistently produced the best results and was selected as the final model.

---

## Hyperparameter Tuning

The Random Forest model was optimized using **GridSearchCV** to identify the best combination of hyperparameters.

---

## Model Evaluation

Evaluation metric used:

**Mean Absolute Error (MAE)**

Model progression:

| Model                                                        |        MAE |
| ------------------------------------------------------------ | ---------: |
| Final Random Forest (Improved Dataset + Feature Engineering) | **12.16K** |

The significant reduction in MAE highlights the impact of improved data preprocessing and feature engineering rather than simply changing algorithms.

---

## Technologies Used

* Python
* Pandas
* NumPy
* Scikit-learn
* Streamlit
* Pickle

---

## Deployment

The trained model was serialized using **Pickle**.

A Streamlit application was developed to provide an interactive interface where users can input job details and receive a salary prediction.

---

## Project Structure

```
salary-estimator/
│
├── data_cleaning.ipynb          # Notebook for data cleaning processes
├── data_eda.ipynb               # Notebook for exploratory data analysis (EDA)
├── model building.ipynb         # Notebook for model building and tuning
├── app.py                       # Streamlit web application
├── glassdoor_scraper.py         # Python scraper script (Selenium based)
├── chromedriver.exe             # WebDriver used by glassdoor_scraper.py
│
├── glassdoor_jobs.csv           # Raw dataset
├── salary_data_cleaned.csv      # Cleaned dataset
├── eda_data.csv                 # Cleaned dataset for EDA visualization
│
├── salary_pipeline.pkl          # Saved trained model pipeline (preprocessor + estimator)
│
├── correlation_visual.png       # Correlation visualization output
├── positions_by_state.png       # State distribution visualization output
├── salary_by_job_title.PNG      # Job title average salary visualization output
└── ReadMe.md                    # Project documentation
```

---

## Future Improvements

* Increase dataset size.
* Incorporate additional features such as years of experience, education level, and remote/hybrid status.
* Experiment with deep learning regression models.
* Deploy the application to Streamlit Community Cloud or another cloud platform.
* Add salary confidence intervals instead of a single prediction.

---

## Key Lessons Learned

This project reinforced an important principle in Machine Learning:

**A better algorithm does not always produce a better model.**

The largest performance improvement came from:

* Better data collection
* Better feature engineering
* Better preprocessing
* Proper encoding
* Building a reusable preprocessing pipeline

rather than switching between different algorithms.

