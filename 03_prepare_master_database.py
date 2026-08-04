import pandas as pd
import os
from urllib.parse import urlparse

# -----------------------------
# Load master database
# -----------------------------
file_path = "output/master_database.xlsx"

df = pd.read_excel(file_path)

print("=" * 60)
print("Preparing Master Database")
print("=" * 60)

print(f"Original Records : {len(df)}")


# -----------------------------
# Extract root domain
# -----------------------------
def extract_domain(value):

    if pd.isna(value):
        return ""

    value = str(value).strip().lower()

    if value == "":
        return ""

    # Add https:// if missing
    if not value.startswith(("http://", "https://")):
        value = "https://" + value

    try:
        domain = urlparse(value).netloc
    except:
        domain = value

    # Remove www.
    if domain.startswith("www."):
        domain = domain[4:]

    return domain


df["Domain"] = df["Domain"].apply(extract_domain)


# -----------------------------
# Remove blank domains
# -----------------------------
df = df[df["Domain"] != ""]


# -----------------------------
# Remove duplicate domains
# -----------------------------
df = df.drop_duplicates(subset=["Domain"])


# -----------------------------
# Remove unwanted columns
# -----------------------------
remove_columns = [
    "Gmail",
    "Password",
    "Unnamed: 1"
]

for col in remove_columns:
    if col in df.columns:
        df.drop(columns=col, inplace=True)


# -----------------------------
# Sort by DR
# -----------------------------
if "DR" in df.columns:
    df["DR"] = pd.to_numeric(df["DR"], errors="coerce")
    df = df.sort_values(by="DR", ascending=False)


# -----------------------------
# Save
# -----------------------------
os.makedirs("database", exist_ok=True)

output_file = "database/master_database_clean.xlsx"

df.to_excel(output_file, index=False)

print(f"Clean Records : {len(df)}")
print(f"Columns       : {len(df.columns)}")
print(f"Saved To      : {output_file}")

print("=" * 60)
print("Completed Successfully")
print("=" * 60)