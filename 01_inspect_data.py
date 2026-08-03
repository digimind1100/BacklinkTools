import pandas as pd

# Read CSV
df = pd.read_csv("input/resume_io.csv")

print("=" * 50)
print("Rows and Columns")
print("=" * 50)
print(df.shape)

print("\n")

print("=" * 50)
print("Column Names")
print("=" * 50)
print(df.columns.tolist())

print("\n")

print("=" * 50)
print("First 5 Rows")
print("=" * 50)
print(df.head())

print("\n")

print("=" * 50)
print("Missing Values")
print("=" * 50)
print(df.isnull().sum())