# Importing libraries

import pandas as pd 
import sqlite3

# Loading file

file_path = 'diabetes_012_health_indicators_BRFSS2015.csv'
try:
    df = pd.read_csv(file_path, header = 1)
    print("Data loaded successfully.")
except FileNotFoundError:
    print("CSV file not found. Check the file path.")

# Previewing data

print("\n Dataset Shape:", df.shape)
print("\n First 5 Rows:")
print(df.head())

# Transforming the data

df.columns = df.columns.str.strip().str.lower().str.replace(' ', '_')
print("\n Cleaned Column Names:")
print(df.columns.tolist())

print("\n Columns after cleaning:", df.columns.tolist())
print("\n Column data types:\n", df.dtypes)


print("\n Null Values Per Column:")
print(df.isnull().sum())

if 'age' in df.columns:
    # CDC age code mapping
    age_mapping = {
        1: '18–24', 2: '25–29', 3: '30–34', 4: '35–39',
        5: '40–44', 6: '45–49', 7: '50–54', 8: '55–59',
        9: '60–64', 10: '65–69', 11: '70–74', 12: '75–79',
        13: '80+'
    }
    df['age_group'] = df['age'].map(age_mapping)
    print("\n 'age_group' column added using CDC age mapping.")


else:
    print("\n No 'age' column found - age_group not created.")

# Database load

conn = sqlite3.connect('diabetes_health.db')
df.to_sql('health_indicators', conn, if_exists = 'replace', index = False)

result = conn.execute("SELECT * FROM health_indicators LIMIT 5").fetchall()
print("\n Sample rows loaded into SQLite:")
for row in result:
    print(row)

conn.close()
print("\n Data Successfully Saved to diabetes_health.db")





# ------------------------------------------
# NEXT STEPS:
# ------------------------------------------
# 1. Include More Demographic Data
#    If available, incorporate features like income level, zip code, or insurance status
#    to gather deeper analysis of health disparities.
#
# 2. Time-Based Analysis
#    If time-series data becomes available, analyze trends in obesity, smoking,
#    and diabetes diagnosis across multiple years.
#
# 3. Predictive Modeling
#    Build a classification model (e.g., logistic regression or decision tree)
#    to predict diabetes risk using behavioral and physical indicators.
#
# 4. Interactive Visualization
#    Create an interactive dashboard using Tableau or Power BI to make findings
#    more accessible to healthcare providers or public health leaders.
#
# 5. Benchmarking
#    Compare this sample’s results with national health statistics published by the CDC.
