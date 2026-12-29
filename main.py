import pandas as pd
import numpy as np

df = pd.read_csv("data/netflix_titles.csv")

print("\n========== NETFLIX DATASET ==========")
print(df.head())

print("\n========== DATASET SHAPE ==========")
print("Rows and Columns:", df.shape)

print("\n========== DATASET INFORMATION ==========")
df.info()

print("\n========== COLUMN NAMES ==========")
print(df.columns.tolist())

print("\n========== MISSING VALUES ==========")
print(df.isnull().sum())

print("\n========== DUPLICATE RECORDS ==========")
print(df.duplicated().sum())

print("\nDataset loaded successfully!")