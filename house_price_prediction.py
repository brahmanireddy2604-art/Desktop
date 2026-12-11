
import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("house_price.csv")

# Display first five rows
print("First Five Rows:")
print(df.head())

# Dataset information
print("\nDataset Information:")
print(df.info())

# Statistical analysis
print("\nStatistical Summary:")
print(df.describe())
