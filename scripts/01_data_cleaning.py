import pandas as pd
import numpy as np

# Loading the Dataset
df = pd.read_csv('/Users/tanaymihani/PycharmProjects/PythonProject-ESG-Impact-Analysis: Bridging Sustainability, Marketing, and Financial Returns/company_esg_financial_dataset.csv')

# Data - Inspection
print("Initial Data Info :")
print(df.info())

# Handling Missing Values (GrowthRate is likely missing for the first year of each company)
df['GrowthRate'] = df['GrowthRate'].fillna(0)


# Data Type Conversion - Ensuring Year is an Integer and CompanyID is a category
df['Year'] = df['Year'].astype(int)
df['CompanyID'] = df['CompanyID'].astype(int)

# Creating a Market Proxy (This represents the 'Return on Growth')
df['Marketing_Intensity'] = (df['Revenue'] * df['GrowthRate']) / 100

# Exporting Data to STATA
output_path = '/Users/tanaymihani/PycharmProjects/PythonProject-ESG-Impact-Analysis: Bridging Sustainability, Marketing, and Financial Returns/cleaned_company_esg_financial_dataset.dta'
df.to_stata(output_path, write_index=False)
print("Sucessfully saved clean Data")