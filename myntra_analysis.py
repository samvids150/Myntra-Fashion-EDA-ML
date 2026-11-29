import pandas as pd

# Load dataset
df = pd.read_csv("Myntra Fasion Clothing.csv")

print("FIRST 5 ROWS:")
print(df.head())

print("\nSHAPE OF DATASET:")
print(df.shape)

print("\nCOLUMN NAMES:")
print(df.columns)

print("\nDATA TYPES:")
print(df.dtypes)

print("\nMISSING VALUES:")
print(df.isnull().sum())

print("\nSTATISTICAL SUMMARY:")
print(df.describe())

print("\nBASIC INFORMATION:")
df.info()