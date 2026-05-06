import pandas as pd

# Load dataset
data = pd.read_csv("data/distillation_data.csv")

# Display first rows
print(data.head())

# Dataset information
print("\nDataset Info:")
print(data.info())

# Statistical summary
print("\nStatistical Summary:")
print(data.describe())

# Missing values
print("\nMissing Values:")
print(data.isnull().sum())

# Correlation matrix
print("\nCorrelation Matrix:")
print(data.corr(numeric_only=True))