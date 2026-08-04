import pandas as pd
import tldextract

# Load cleaned database
df = pd.read_excel("database/master_database_clean.xlsx")

print("=" * 60)
print("Extracting Root Domains")
print("=" * 60)

# Keep original value
df["Original Domain"] = df["Domain"]

# Function to extract root domain
def get_root_domain(domain):

    if pd.isna(domain):
        return ""

    domain = str(domain).strip().lower()

    extracted = tldextract.extract(domain)

    if extracted.domain == "":
        return ""

    return extracted.top_domain_under_public_suffix


df["Root Domain"] = df["Domain"].apply(get_root_domain)

# Remove empty root domains
df = df[df["Root Domain"] != ""]

# Remove duplicate root domains
before = len(df)

df = df.drop_duplicates(subset=["Root Domain"])

after = len(df)

# Save
output_file = "database/master_database_root.xlsx"

df.to_excel(output_file, index=False)

print(f"Before Deduplication : {before}")
print(f"After Deduplication  : {after}")
print(f"Duplicates Removed   : {before-after}")

print(f"\nSaved to:\n{output_file}")

print("=" * 60)
print("Completed Successfully")
print("=" * 60)