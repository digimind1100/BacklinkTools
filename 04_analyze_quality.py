import pandas as pd

# Load cleaned database
df = pd.read_excel("database/master_database_clean.xlsx")

print("=" * 70)
print("BACKLINK QUALITY ANALYSIS REPORT")
print("=" * 70)

print(f"\nTotal Domains : {len(df)}")

# ---------------------------------------------------
# DR Analysis
# ---------------------------------------------------

if "DR" in df.columns:

    df["DR"] = pd.to_numeric(df["DR"], errors="coerce")

    print("\n" + "=" * 70)
    print("DOMAIN RATING (DR)")
    print("=" * 70)

    print(f"90 - 100 : {((df['DR']>=90)).sum()}")
    print(f"70 - 89  : {((df['DR']>=70)&(df['DR']<90)).sum()}")
    print(f"50 - 69  : {((df['DR']>=50)&(df['DR']<70)).sum()}")
    print(f"30 - 49  : {((df['DR']>=30)&(df['DR']<50)).sum()}")
    print(f"0  - 29  : {((df['DR']<30)).sum()}")
    print(f"Missing  : {df['DR'].isna().sum()}")

# ---------------------------------------------------
# Website Types
# ---------------------------------------------------

if "Type" in df.columns:

    print("\n" + "=" * 70)
    print("WEBSITE TYPES")
    print("=" * 70)

    print(df["Type"].fillna("Unknown").value_counts())

# ---------------------------------------------------
# Source Sheets
# ---------------------------------------------------

print("\n" + "=" * 70)
print("SOURCE SHEETS")
print("=" * 70)

print(df["Source Sheet"].value_counts())

# ---------------------------------------------------
# Missing Data
# ---------------------------------------------------

print("\n" + "=" * 70)
print("MISSING VALUES")
print("=" * 70)

print(df.isnull().sum())

# ---------------------------------------------------
# Top DR Websites
# ---------------------------------------------------

if "DR" in df.columns:

    print("\n" + "=" * 70)
    print("TOP 25 HIGHEST DR DOMAINS")
    print("=" * 70)

    cols = ["Domain"]

    if "DR" in df.columns:
        cols.append("DR")

    if "Traffic" in df.columns:
        cols.append("Traffic")

    if "Type" in df.columns:
        cols.append("Type")

    print(df[cols].sort_values(by="DR", ascending=False).head(25))

print("\n" + "=" * 70)
print("Analysis Complete")
print("=" * 70)