# Week 3 – Baseline Business Metrics Report

## 1. Project Overview

**Project:** PropValue Real Estate Analytics  
**Role:** Data Analyst Intern  
**Company:** Cynaris Solutions  
**Reporting Period:** Week 3

## 2. Dataset Overview

The analysis uses the real estate listings dataset containing 600 property records across multiple cities and property categories.

- Total records: 600
- Sale listings: 463
- Rental listings: 137
- Dataset period: January 2023 – December 2024

## 3. Baseline Business KPIs

| KPI | Baseline Value |
|---|---:|
| Total Listings | 600 |
| Sale Listings | 463 |
| Rental Listings | 137 |
| Sold Properties | 165 |
| Sold Rate | 35.64% |
| Average Sale Price per Sq.Ft. | ₹10,242.80 |
| Median Sale Price per Sq.Ft. | ₹8,384.00 |
| Average Days to Sell | 167.95 |
| Average Days for Unsold Listings | 190.29 |

## 4. Key Observations

1. Sale listings account for 77.17% of the dataset, while rental listings account for 22.83%.
2. Out of 463 sale listings, 165 properties are marked as sold.
3. The baseline sold rate is 35.64%.
4. The average sale price is ₹10,242.80 per square foot.
5. Sold properties have an average of 167.95 days on market, compared with 190.29 days for unsold listings.

## 5. Data Pipeline

A reusable Python data pipeline was developed using Pandas.

The pipeline performs the following operations:

- Loads the original real estate dataset.
- Converts listing dates into datetime format.
- Removes duplicate records.
- Handles rows with missing essential values.
- Filters invalid property prices and areas.
- Calculates baseline business metrics.
- Saves the cleaned dataset in the processed data folder.

**Pipeline script:** `src/data_pipeline.py`

**Output file:** `data/processed/cleaned_realestate_listings.csv`

## 6. Version Control

The project is maintained using Git and GitHub.

The following project files have been added to the repository:

- `dashboard/app.py`
- `src/data_pipeline.py`
- `notebooks/01_data_exploration.ipynb`
- Week 2 EDA and KPI report

## 7. Conclusion

The baseline metrics establish the initial performance of the PropValue real estate dataset. The reusable data pipeline provides a repeatable method for preparing data and calculating business metrics.

These baseline values will support future analysis, dashboard improvements, and property valuation model development.