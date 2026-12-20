# PropValue Real Estate Analytics
## Week 2 – EDA Summary and Business KPI Analysis

### 1. Project Overview

The objective of this analysis is to understand real estate listing patterns, property prices, transaction distribution and selling performance using the provided property listings dataset.

The primary dataset contains 600 property listings and 15 columns covering property details, pricing, location and transaction information.

### 2. Exploratory Data Analysis (EDA)

**Dataset Quality**
- Total records: 600
- Total columns: 15
- Missing values: 0
- Duplicate rows: 0
- Unique localities: 218

**Transaction Distribution**
- Sale listings: 463 (77.17%)
- Rental listings: 137 (22.83%)

**Property Price Analysis**

The overall average price per square foot is ₹10,444.07, while the median is ₹8,401.

Property type has a strong relationship with price differences:
- Villas have the highest average price per square foot.
- Plots have the lowest average price per square foot.
- 4BHK properties are more expensive per square foot than 1BHK, 2BHK and 3BHK properties in this dataset.

**Correlation Analysis**

The correlation matrix shows:
- Price per square foot and total property price have a positive correlation of 0.76.
- Age, area, floor and parking show very weak linear correlations with price per square foot in the combined dataset.

Total property price should not be treated as an independent predictor of price per square foot because the two measures are mathematically related.

**Selling Performance**
- Sold properties: 165
- Unsold properties: 298
- Sold rate: 35.64%
- Average days on market for sold properties: 167.95
- Average days on market for unsold properties: 190.29

Sold listings have approximately 22 fewer average days on the market than unsold listings.

### 3. Monthly Listing Trends

The dataset covers January 2023 to December 2024.

- Highest monthly listing count: May 2023 (35).
- Lowest monthly listing count: December 2024 (17).
- Largest monthly increase: December 2023 (77.78%).
- Largest monthly decrease: November 2023 (-43.75%).

The monthly listing count fluctuates rather than showing a consistent upward trend.

### 4. Monthly Sale Price Trends

Monthly average sale prices were calculated using sale listings only.

- Highest monthly average: April 2023 (₹13,654.81 per sq.ft.).
- Lowest monthly average: April 2024 (₹7,871.42 per sq.ft.).
- Largest monthly increase: April 2023 (45.13%).
- Largest monthly decrease: October 2024 (-27.53%).

Monthly average prices fluctuate considerably. These changes may partly reflect differences in the types and locations of properties listed in each month.

### 5. Business KPI Summary

| Business KPI | Value |
|---|---:|
| Total Listings | 600 |
| Sale Listings | 463 |
| Rental Listings | 137 |
| Sold Properties | 165 |
| Sold Rate | 35.64% |
| Average Sale Price per Sq.Ft. | ₹10,242.80 |
| Median Sale Price per Sq.Ft. | ₹8,384.00 |
| Average Days on Market – Sold | 167.95 |
| Average Days on Market – Unsold | 190.29 |

### 6. KPI Formulas

1. **Total Listings:** Count of all property records.
2. **Sale Listings:** Count of records where transaction type is Sale.
3. **Rental Listings:** Count of records where transaction type is Rent.
4. **Sold Rate:** (Sold Sale Listings / Total Sale Listings) × 100.
5. **Average Sale Price:** Mean of price per square foot for sale listings.
6. **Median Sale Price:** Median of price per square foot for sale listings.
7. **Average Days on Market:** Mean of days on market, calculated separately for sold and unsold sale listings.
8. **Monthly Listing Change:** ((Current Month Listings - Previous Month Listings) / Previous Month Listings) × 100.
9. **Monthly Sale Price Change:** ((Current Month Average Sale Price - Previous Month Average Sale Price) / Previous Month Average Sale Price) × 100.

### 7. Key Business Observations

1. Sale properties account for the majority of listings.
2. The sold rate is 35.64%, indicating that most sale listings in this dataset are marked as unsold.
3. Property type is associated with substantial differences in average price per square foot.
4. Monthly listing counts and average sale prices fluctuate over the two-year period.
5. Sold properties have a lower average number of days on the market than unsold properties.

### 8. Limitations

- The dataset contains only 600 listings across 218 localities.
- Some localities have very few records, limiting the reliability of locality-level comparisons.
- Monthly price changes may be affected by changes in property mix.
- Correlation does not establish causation.
- The findings describe the supplied dataset and should not automatically be treated as representative of the entire real estate market.

### 9. Conclusion

The Week 2 analysis provides an initial understanding of property prices, transaction patterns, selling performance and monthly trends.

The calculated KPIs establish a baseline for further analysis and support the next stages of the PropValue Real Estate Analytics project, including micro-market comparisons and property valuation modelling.