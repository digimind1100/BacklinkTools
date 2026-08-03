import pandas as pd
import glob
import os

# Find the first CSV file in the input folder
csv_files = glob.glob("input/*.csv")

if len(csv_files) == 0:
    print("❌ No CSV file found in the input folder.")
    exit()

input_file = csv_files[0]

print(f"Reading: {input_file}")

# Read the CSV
df = pd.read_csv(input_file)

# Sort by Authority Score (highest first)
df = df.sort_values(by="Domain ascore", ascending=False)

# Create output folder if it doesn't exist
os.makedirs("output", exist_ok=True)

# Save to Excel
output_file = "output/resume_io_sorted.xlsx"
df.to_excel(output_file, index=False)

print("\n✅ Export completed successfully!")
print(f"Rows: {len(df)}")
print(f"Highest AS: {df['Domain ascore'].max()}")
print(f"Lowest AS: {df['Domain ascore'].min()}")
print(f"Saved to: {output_file}")