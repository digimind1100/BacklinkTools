import pandas as pd

# Read the CSV
df = pd.read_csv("input/resume_io.csv")

# Keep only the useful columns
clean_df = df[
    [
        "Root Domain",
        "AS",
        "Backlinks",
        "Country / IP",
        "First Seen",
        "Last Seen"
    ]
]

# Save all rows
clean_df.to_csv("output/resume_io_clean.csv", index=False)

print(f"Original rows: {len(df)}")
print(f"Saved rows: {len(clean_df)}")
print(clean_df.head(10))