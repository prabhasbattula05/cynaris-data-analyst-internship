# PropValue Real Estate Analytics
## Week 1 – Stakeholder Brief and Data Inventory

**Role:** Data Analyst Intern  
**Department:** Data Engineering  
**Project:** PropValue Real Estate Analytics  
**Week:** 1

---

## 1. Project Overview

PropValue is a real estate analytics project focused on understanding property market prices, estimating fair property values and comparing different micro-markets.

The main objective is to analyze property listing data and develop insights that can support property valuation decisions.

The project aims to:
- Analyze property price trends across three micro-markets.
- Identify factors associated with property prices.
- Develop fair property value estimates.
- Build an interactive map dashboard.
- Develop an API endpoint for property valuation queries.

## 2. Key Analytical Questions

The following five questions will guide the analysis:

1. How do property prices differ across the three selected micro-markets?
2. Which property characteristics are associated with higher property prices?
3. How do property type, size and age influence property valuation?
4. How do sale listings differ in selling status and days on market?
5. Can we build a regression model to estimate fair property value?

## 3. Data Inventory

Three datasets were provided for analysis.

| Dataset | Rows | Columns | Purpose |
|---|---:|---:|---|
| Real Estate Listings | 600 | 15 | Main property market analysis |
| Product Catalogue | 30 | 8 | Supplementary product information |
| Customer Profiles | 15 | 16 | Supplementary client and project information |

### Primary Dataset

The real estate listings dataset contains property information such as:
- City and locality
- Property type
- Area in square feet
- Price per square foot
- Total property price
- Property age
- Floor and parking
- Furnishing status
- Listing date
- Days on market
- Transaction type and sold status

## 4. Data Quality Assessment

The following checks were performed:

| Quality Check | Result |
|---|---|
| Missing values in listings | 0 |
| Duplicate rows in listings | 0 |
| Missing values in product catalogue | 0 |
| Duplicate rows in product catalogue | 0 |
| Missing values in customer profiles | 7 |
| Duplicate rows in customer profiles | 0 |

The seven missing values in customer profiles were found in the `actual_end_date` column.

The listings dataset was selected as the primary dataset because it contains the information required for property market analysis.

## 5. Preliminary Data Analysis

### City Analysis

The dataset contains listings from eight cities:

- Chennai
- Pune
- Mumbai
- Bengaluru
- Hyderabad
- Delhi NCR
- Ahmedabad
- Kolkata

Bengaluru has 73 listings, while Chennai has 93 listings.

### Property Type Analysis

The analysis found differences in average price per square foot across property types.

- Villas have the highest average price.
- Plots have the lowest average price.
- Property type appears to be an important factor associated with property prices.

### Sale Listing Analysis

Out of 600 total listings:

- Sale listings: 463
- Rental listings: 137

Among the 463 sale listings:

- Sold: 165
- Not sold: 298

The average days on market was approximately 168 days for sold listings and 190 days for unsold listings.

### Outlier Assessment

The Interquartile Range (IQR) method was used to identify potential outliers in sale prices per square foot.

- Lower limit: -6,157.25
- Upper limit: 25,908.75
- Potential outliers: 0

No records were removed based on this test.

## 6. Preliminary Micro-Market Selection

Three provisional micro-markets were selected for further investigation.

| City | Locality | Listings | Average Price per Sqft |
|---|---|---:|---:|
| Bengaluru | BEN-Sector-6 | 7 | ₹10,276.86 |
| Chennai | CHE-Sector-30 | 5 | ₹12,852.80 |
| Pune | PUN-Sector-21 | 7 | ₹9,774.14 |

Chennai has the highest average price among the selected localities, while Pune has the lowest.

These are preliminary findings because the selected localities have small sample sizes. Their suitability needs further validation.

## 7. Data Limitations

- The number of listings varies across localities.
- Some localities have very few property records.
- The supplementary datasets do not have a reliable property-level join with the listings dataset.
- Historical time-series data may be insufficient for reliable price trend forecasting.
- The selected micro-markets require further validation.

## 8. Week 1 Conclusion

The initial data exploration established the structure, completeness and reliability of the available datasets.

The real estate listings dataset is suitable for preliminary property market analysis. Initial comparisons revealed differences across cities, property types and sale statuses.

The next stage will focus on developing a data pipeline, calculating baseline metrics and preparing the data for deeper valuation analysis.

---

**Prepared by:** Data Analyst Intern