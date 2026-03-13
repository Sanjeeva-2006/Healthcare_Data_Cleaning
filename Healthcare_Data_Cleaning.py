# Healthcare Data Cleaning Assignment

# Import required libraries
import pandas as pd
import numpy as np


# ------------------------------------------------
# Step 1: Create the dataset
# ------------------------------------------------

data = {
    'patient_id': [101,102,103,104,105,106,107,108,109,110,
                   111,112,113,114,115,101,107,118,119,120],

    'age': ['25','34',None,'45','29',None,'38','52','27','41',
            '33','unknown','48','26','35','25','38','31',None,'44'],

    'weight': ['70','65','80',None,'75',None,'68','90','72','85',
               '78',None,'82','69','N/A','70','68','74',None,'88'],

    'blood_pressure': [120,130,None,140,125,None,135,None,118,145,
                       128,None,138,122,None,120,135,126,None,142],

    'medication': ['Aspirin','Metformin','Lisinopril',None,'Aspirin',
                   'Metformin','Lisinopril','Aspirin',None,'Metformin',
                   'Lisinopril','Aspirin',None,'Metformin','Aspirin',
                   'Aspirin','Lisinopril','Metformin','Aspirin',None],

    'insurance_provider': ['Blue Cross','Aetna','Cigna','UnitedHealth',None,
                           'Blue Cross','Aetna','Cigna','UnitedHealth','Blue Cross',
                           'Aetna',None,'UnitedHealth','Blue Cross','Aetna',
                           'Blue Cross','Aetna','Cigna','UnitedHealth',None]
}

df = pd.DataFrame(data)

print("Original Dataset")
print(df.head())


# ------------------------------------------------
# Task 1: Inspect the Data
# ------------------------------------------------

print("\nDataset Information")
print(df.info())

print("\nMissing Values in Each Column")
print(df.isnull().sum())

print("\nPercentage of Missing Values")
print((df.isnull().sum() / len(df)) * 100)

print("\nTotal Duplicate Rows")
print(df.duplicated().sum())


# ------------------------------------------------
# Task 2: Data Type Conversion
# ------------------------------------------------

print("\nConverting age and weight to numeric")

df['age'] = pd.to_numeric(df['age'], errors='coerce')
df['weight'] = pd.to_numeric(df['weight'], errors='coerce')

print("\nMissing values after conversion")
print("Age:", df['age'].isnull().sum())
print("Weight:", df['weight'].isnull().sum())

# Convert insurance_provider to category
df['insurance_provider'] = df['insurance_provider'].astype('category')

print("\nUpdated Data Types")
print(df.dtypes)


# ------------------------------------------------
# Task 3: Handle Missing Values
# ------------------------------------------------

print("\nFilling Missing Values")

# Fill numeric columns with median
df['age'].fillna(df['age'].median(), inplace=True)
df['weight'].fillna(df['weight'].median(), inplace=True)
df['blood_pressure'].fillna(df['blood_pressure'].median(), inplace=True)

# Fill medication with mode
df['medication'].fillna(df['medication'].mode()[0], inplace=True)

# Add new category then fill missing insurance values
df['insurance_provider'] = df['insurance_provider'].cat.add_categories('Unknown')
df['insurance_provider'].fillna('Unknown', inplace=True)

print("\nMissing values after cleaning")
print(df.isnull().sum())


# ------------------------------------------------
# Task 4: Handle Duplicates
# ------------------------------------------------

print("\nDuplicate rows based on patient_id")
print(df[df.duplicated(subset=['patient_id'], keep=False)])

print("\nShape before removing duplicates:", df.shape)

# Remove duplicates
df = df.drop_duplicates(subset=['patient_id'], keep='first')

print("Shape after removing duplicates:", df.shape)


# ------------------------------------------------
# Task 5: Final Verification Report
# ------------------------------------------------

print("\nFinal Verification Report")

print("\nFinal Dataset Shape:", df.shape)

print("\nRemaining Missing Values")
print(df.isnull().sum())

print("\nRemaining Duplicate patient_id values")
print(df.duplicated(subset=['patient_id']).sum())

print("\nFinal Data Types")
print(df.dtypes)

print("\nCleaned Dataset Preview")
print(df.head())