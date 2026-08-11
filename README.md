## Diabetes Health Indicator Analysis

An end-to-end public health analytics project examining how diabetes rates vary across demographic, lifestyle, and health-related factors in 253,680 survey responses.




[View the Interactive Tableau Dashboard](https://public.tableau.com/views/HealthIndicatorAnalysis/DiabetesHealthIndicatorDashboard?:language=en-US&:sid=&:redirect=auth&:display_count=n&:origin=viz_share_link)

[Open the Jupyter Notebook](https://github.com/HCBrooks-lab/Diabetes-Health-Indicator-Analysis/blob/main/notebooks/diabetes_health_exploratory_analysis.ipynb)



## Project Overview

This project uses 2015 Behavioral Risk Factor Surveillance System (BRFSS) data to explore patterns associated with diabetes. The workflow covers data preparation, validation, SQL analysis, exploratory analysis in Python, and interactive dashboard development in Tableau Public.

The analysis is descriptive: it identifies differences between groups but does not claim that any factor causes diabetes.

## Questions Explored

- What percentage of respondents reported diabetes?

- How does the diabetes rate vary by age group and BMI category?

- How do rates compare between male and female respondents?

- How do blood pressure status and smoking history relate to diabetes rates?

## Dataset

The analysis uses a cleaned version of the 2015 BRFSS survey distributed through Kaggle. The working dataset contains 253,680 respondent records.

### Key fields used in the analysis include:

- Diabetes outcome

- Age group

- Sex

- Body mass index (BMI)

- Blood pressure status

- History of smoking at least 100 cigarettes

- A validated, analysis-ready export was created for Tableau with 253,680 rows and 10 labeled fields.

## Analysis Workflow

- Extract — Loaded the health indicator data from CSV.

- Transform: Reviewed data quality, standardized fields, created readable categories, and added a binary diabetes case indicator.

- Load and analyze: Stored the prepared data in SQLite and used SQL, pandas, and Jupyter Notebook for validation and exploratory analysis.

- Visualize: Exported a Tableau-ready dataset and built two connected dashboards in Tableau Public.

## Key Findings

- Overall diabetes rate: 13.9% of respondents reported diabetes.

- Age: The rate generally increased with age and peaked at 21.8% among respondents ages 70–74.

- BMI: Respondents categorized as obese had the highest rate at 23.4%, compared with 5.7% for those in the healthy-weight category.

- Sex: The rate was 15.2% for male respondents and 13.0% for female respondents.

- Blood pressure: Respondents with high blood pressure had a 24.4% diabetes rate, compared with 6.0% among those without high blood pressure.

- Smoking history: Respondents who had smoked at least 100 cigarettes had a 16.3% rate, compared with 12.1% among those who had not.

These results describe patterns within the dataset and should not be interpreted as evidence of causation.

## Tableau Dashboards

The Tableau Public workbook contains six worksheets organized into two connected dashboards:

- Health Indicator Overview

- Overall diabetes rate

- Diabetes rate by age group

- Diabetes rate by BMI category

- Risk Factors

- Diabetes rate by blood pressure status

- Diabetes rate by sex

- Diabetes rate by smoking history

- Navigation buttons allow users to move between the dashboards, with the overview displayed as the opening view.

## Tools and Skills

- Python and pandas
Data cleaning, transformation, validation, and analysis

- SQLite and SQL
Structured storage, grouped analysis, and calculation checks

- Jupyter Notebook
Reproducible exploratory analysis and documentation

- Tableau Public
Interactive visualization and dashboard design

- Power BI
Supporting data preparation and normalization

- VS Code
Project development and file management

## Example SQL Analysis

This query calculates the diabetes rate by age group while counting only confirmed diabetes cases.

```sql
SELECT
    age_group,
    COUNT(*) AS respondents,
    SUM(
        CASE 
            WHEN diabetes_012 = 2 THEN 1 
            ELSE 0 
        END
    ) AS diabetes_cases,
    ROUND(
        100.0 * SUM(
            CASE 
                WHEN diabetes_012 = 2 THEN 1 
                ELSE 0 
            END
        ) / COUNT(*),
        1
    ) AS diabetes_rate_pct
FROM health_indicators
GROUP BY age_group
ORDER BY age_group;
```

## Repository Structure

```text
.
├── data/
│   └── processed/
│       └── diabetes_tableau_ready.csv
├── images/
├── notebooks/
│   └── diabetes_health_exploratory_analysis.ipynb
├── scripts/
├── README.md
├── LICENSE
└── .gitignore
```

## Reproducing the Analysis

1. Clone this repository.

2. Install the Python libraries used in the notebook and scripts.

3. Run the ETL workflow to prepare the data and SQLite database.

4. Open the Jupyter Notebook to review the analysis and validation steps.

5. Connect Tableau Public to data/processed/diabetes_tableau_ready.csv to recreate or extend the dashboards.

## Limitations

The data comes from a cross-sectional survey, so the analysis cannot establish cause and effect.

BRFSS health indicators are self-reported and may contain recall or reporting bias.

The results reflect 2015 survey data and may not represent current diabetes patterns.

The reported rates are descriptive and are not adjusted for survey design weights or other confounding factors.

## Data Sources

- Diabetes Health Indicators Dataset — Kaggle

2015 BRFSS Survey Data and Documentation — CDC

## License

This project is available under the MIT License.
