# Name: Animesh Bhawnani
# Roll Number: RU-25-10194
# Unit: 5 | Question: 5.1 - End-to-End Sales Data Cleaning and Aggregation

from pathlib import Path
import pandas as pd
import numpy as np

folder = Path(__file__).parent
file = folder / "sales.csv"

# Create sample CSV if it does not exist
if not file.exists():
    data = {
        "Order_ID": list(range(101, 116)),
        "Date": pd.date_range("2026-12-01", periods=15),

        "Region": ["North", "South", "East", "West", "North",
                   "South", np.nan, "East", "North", "West",
                   "South", "North", "East", "West", "North"],

        "Category": ["Electronics", "Stationery", "Furniture"] * 5,

        "Product": ["Mouse", "Pen", "Chair", "Keyboard", "Book",
                    "Table", "Mouse", "Pen", "Chair", "Keyboard",
                    "Book", "Table", "Mouse", "Pen", "Chair"],

        "Units_Sold": [5, 10, 2, 4, np.nan, 3, 6, 8, 2, 5,
                       7, 3, 5, 10, 2],

        "Unit_Price": [500, 20, 1500, 800, 100, 3000, np.nan,
                       20, 1500, 800, 100, 3000, 500, 20, 1500]
    }

    df = pd.DataFrame(data)

    # Add two duplicate rows
    df = pd.concat([df, df.iloc[:2]], ignore_index=True)
    df.to_csv(file, index=False)

# Read CSV file
df = pd.read_csv(file)

print("Original DataFrame:")
print(df.to_string(index=False))

print("\nOriginal rows:", len(df))
print("Duplicates removed:", df.duplicated().sum())

# Remove duplicates
df = df.drop_duplicates().copy()

# Replace missing values
for col in ["Units_Sold", "Unit_Price"]:
    df[col] = df[col].fillna(df[col].median())

df["Region"] = df["Region"].fillna(df["Region"].mode()[0])
df["Units_Sold"] = df["Units_Sold"].astype(int)

print("Clean rows:", len(df))
print("Missing values remaining:", df.isna().sum().sum())

# Series arithmetic and alignment
df["Total_Sales"] = df["Units_Sold"] * df["Unit_Price"]

print("\nCleaned DataFrame:")
print(df.to_string(index=False))

# Indexing using iloc
print("\nFirst five orders:")
print(df.iloc[:5])

# Filtering using loc
print("\nOrders worth at least Rs. 2000:")
print(df.loc[df["Total_Sales"] >= 2000])

# Descriptive statistics
print("\nDescriptive Statistics:")
print(df.describe().round(2))

# Grouped summaries
summaries = []

for group in ["Region", "Category", ["Region", "Category"]]:
    print("\nSummary by", group)
    summary = df.groupby(group)["Total_Sales"].agg(["sum", "mean", "count"])
    print(summary.round(2))
    summaries.append(summary.reset_index())

# Save cleaned data and all summaries
df.to_csv(folder / "clean_sales.csv", index=False)

result = pd.concat(summaries, ignore_index=True)
result.to_csv(folder / "sales_summary.csv", index=False, float_format="%.2f")

print("\nCleaned data and sales summary saved successfully.")