[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

# Diabetes Health Indicator Analysis

**Project Type:** Exploratory Data Analysis (EDA)  
**Dataset:** BRFSS Public Health Indicators  
**Tools:** Python, Pandas, SQLite, SQL, Jupyter Notebook, Power BI  
**Focus:** Identifying demographic patterns in diabetes prevalence

## Recent Update (April 2026)
- Revisited calculations for accuracy, which includes diabetes rates by age      and gender.
- Improved chart labeling for clearer and more honest interpretation.
- Refined SQL queries to ensure consistency in grouped counts and rate
  calculations. 


## Project Overview
This project demonstrates a simple ETL (Extract, Transform, Load) pipeline and
exploratory SQL analysis using a public health indicators dataset related to diabetes. Due to the size and structure of the original dataset, a subset of relevant variables was selected for analysis, focusing on demographic indicators such as age group, gender, BMI, and smoking status. 

The analysis explores how diabetes varies across demographic groups using Python, SQLite, and SQL queries. 


## Skills Demonstrated
- Problem definition and analytical framing
- Data extraction and transformation using Python
- SQL-based data analysis with SQLite
- Exploratory data analysis (EDA)
- Data visualization and insight communication
- Building a reproducible ETL workflow

---

## Problem Statement
Public health organizations need to understand which demographic groups may be at higher risk for diabetes in order to support targeted prevention efforts and health business strategies. 

This project explores demographic patterns in diabetes prevalence using a structured ETL and analysis workflow.


## Key Insights
- Diabetes prevalence increases significantly across older age groups.
- Diabetes rates between males and females appear relatively similar in this dataset.
- High blood pressure shows a strong relationship with diabetes outcomes. 
  

## Methodology

### Extract 
Raw health indicator data was loaded from a CSV dataset. 

### Transform
Data cleaning included: 
- Initial dataset normalization and inspection
- Standardizing column names
- Handling missing values
- Selecting a subset of relevant variables for analysis
- Preparing fields for analysis

### Load
Cleaned data was inserted into a SQLite database:
diabetes_health.db

---

## Tools Used
- Python
- Pandas
- SQLite
- SQL
- Jupyter Notebook
- VS Code
- Power BI (data preparation and normalization)


## Visual Insights

### Gender Distribution of Respondents
![Gender Distribution](images/gender_distribution.png)

The dataset includes approximately 253,680 respondents, with females slightly outnumbering males. This gives context for interpreting demographic patterns in the analysis. 

### Age Distribution of Respondents
![Age Distribution of Respondents](images/diabetes_age_chart.png)

Respondents appear across all age groups, with higher counts in the middle-to-older age ranges. This provides context for interpreting demographic patterns observed in this analysis. 


## Example SQL Query
```sql
SELECT age_group,
       COUNT(*) AS total,
       SUM(diabetes_012) AS diabetes_cases,
       ROUND(CAST(SUM(diabetes_012) AS FLOAT) / COUNT(*), 2) AS diabetes_rate
FROM health_indicators
GROUP BY age_group;
```


## How to Reproduce This Analysis
1. Clone this repository
2. Install required Python libraries
3. Run the ETL script to prepare the dataset
4. Execute SQL queries to analyze the data
5. Open the Jupyter notebook to explore the visual analysis


## Repository Structure
```
data/        → Raw dataset 
images/      → Charts generated from the analysis
notebooks/   → Jupyter notebook for EDA
scripts/     → Python scripts for ETL and SQL analysis
README.md    → Project documentation
LICENSE      → MIT license
.gitignore   → Hidden system files
```


## Limitations & Future Improvements
- Explore additional relationships between multiple health indicators using
  multivariate analysis. 
- Investigate additional lifestyle factors that may influence diabetes outcomes. 
- Build an interactive dashboard to visualize diabetes risk factors and demographic
  patterns. 



## Data Source
Kaggle public health dataset. 



## Author
H. Brooks

