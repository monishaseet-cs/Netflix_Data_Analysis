
import pandas as pd
import numpy as np

# Load Netflix Dataset
df = pd.read_csv("data/netflix_titles.csv")

# Display first 5 records
print("\n========== NETFLIX DATASET ==========")
print(df.head())

# Dataset shape
print("\n========== DATASET SHAPE ==========")
print("Rows and Columns:", df.shape)

# Dataset information
print("\n========== DATASET INFORMATION ==========")
print(df.info())

# Column names
print("\n========== COLUMN NAMES ==========")
print(df.columns.tolist())

# Missing values
print("\n========== MISSING VALUES ==========")
print(df.isnull().sum())

# Duplicate records
print("\n========== DUPLICATE RECORDS ==========")
print(df.duplicated().sum())

print("\nDataset loaded successfully!")
