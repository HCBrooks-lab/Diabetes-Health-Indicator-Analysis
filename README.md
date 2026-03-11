[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

# Diabetes Health Indicator Analysis


## Project Overview
This project demonstrates a simple ETL (Extract, Transform, Load) pipeline and exploratory SQL analysis using a public health indicators dataset related to diabetes.

This analysis explores how diabetes prevalence varies across demographic groups such as age and gender, using Python, SQLite, and SQL queries. 


## Skills Demonstrated
- Problem Statement
- Key Insights
- Methodology
- Tools Used
- Visual Insights
- Data extraction and transformation using Python.
- SQL-based analysis with SQLite.
- Exploratory data analysis and visualization.
- Building a reproducible ETL workflow.


## Visualization Preview
![Diabetes Rate by Age Group](images/diabetes_age_chart.png)


---

## Problem Statement
Public health organizations need to understand which demographic groups may be at higher risk for diabetes in order to support targeted prevention efforts and health business strategies. 

This project explores demographic patterns in diabetes prevalence using a structured ETL and analysis workflow.



## Key Insights
- Diabetes prevalence increases significantly across older age groups.
- Diabetes rates between males and females were relatively similar in this dataset.
- Age appears to be a stronger differentiating factor than gender in the analyzed sample.



## Methodology

# Extract 
Raw health indicator data was loaded from a CSV dataset. 

# Transform
Data cleaning included: 
- Standardizing column names
- Handling missing values
- Preparing fields for analysis

# Load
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



## Visual Insights

### Gender Distribution of Respondents
![Gender Distribution](images/gender_distribution.png)

The dataset includes approximately 253,680 respondents, with females slightly outnumbering males. This gives context for interpreting demographic patterns in the analysis. 

### Diabetes by Age Group
![Diabetes Rate by Age Group](images/diabetes_age_chart.png)

Diabetes prevalence increases across older age groups, suggeting that age may be a stronger differentiating factor than gender in this dataset. 



## Example SQL Query
```sql
SELECT age_group,
       COUNT(*) AS total,
       SUM(diabetes_012) AS diabetes_cases,
       ROUND(CAST(SUM(diabetes_012) AS FLOAT) / COUNT(*), 2) AS diabetes_rate
FROM health_indicators
GROUP BY age_group;
```



## Project Files
```
etl.diabetes.py                    # ETL pipeline
analyze_diabetes_sql.py            # SQL analysis
viz_diabetes.ipynb                 # Analysis Visualizations
diabetes_health.db                 # SQLite database
diabetes_012_health_indicators.csv # Raw dataset
README.md
```


## Limitations & Future Improvements
- Expand analysis to additional demographic factors.
- Add time-based trend analysis.
- Explore predictive modeling techniques.
- Build an interactive dashboard version.



## Data Source
Kaggle public health dataset. 



## Author
H. Brooks

