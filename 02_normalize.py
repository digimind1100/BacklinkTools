import pandas as pd
import os

# File path
file_path = "input/resume_builder_backlinks.xlsx"

# Read all sheets
sheets = pd.read_excel(file_path, sheet_name=None)

master_data = []

for sheet_name, df in sheets.items():

    print(f"Processing: {sheet_name}")

    # Add source sheet
    df["Source Sheet"] = sheet_name

    # Standardize domain column
    if "100% Working Mix backlinks" in df.columns:
        df.rename(columns={"100% Working Mix backlinks": "Domain"}, inplace=True)

    if "Backlinks" in df.columns:
        df.rename(columns={"Backlinks": "Domain"}, inplace=True)

    if "Root domain" in df.columns:
        df.rename(columns={"Root domain": "Domain"}, inplace=True)

    # Keep only if a Domain column exists
    if "Domain" in df.columns:
        master_data.append(df)

# Merge all sheets
master_df = pd.concat(master_data, ignore_index=True)

# Create output folder
os.makedirs("output", exist_ok=True)

# Save master database
master_df.to_excel("output/master_database.xlsx", index=False)

print("\n===================================")
print("Master Database Created Successfully")
print("===================================")
print(f"Total Records: {len(master_df)}")
print(f"Total Columns: {len(master_df.columns)}")