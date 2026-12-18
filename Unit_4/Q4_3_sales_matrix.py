# Name: Animesh Bhawnani
# Roll Number: RU-25-10194
# Unit: 4 | Question: 4.3 - NumPy Sales Matrix Analyzer

from pathlib import Path
import numpy as np

# Create random sales data
rng = np.random.default_rng(42)
values = rng.integers(100, 1001, 120)
sales = values.reshape(30, 4)

# Replace invalid values with store-wise medians
sales[2, 0] = -1
sales[8, 2] = -1

invalid = sales < 0
masked = np.ma.masked_where(invalid, sales)
medians = np.ma.median(masked, axis=0)
sales = np.where(invalid, medians, sales)

print("Replacements:", sales[invalid])

print("\nSales Matrix:")
print(sales)

# Reshaping
blocks = sales.reshape(3, 10, 4)

print("\n10-Day Blocks:")
print(blocks)

print("\nShapes:", values.shape, sales.shape, blocks.shape)

# Indexing and slicing
print("First 10 days, store 1:", blocks[0, :, 0])
print("Week 2, store 3:", sales[7:14, 2])

# Row-wise and column-wise statistics
for axis in [0, 1]:
    print("\nPer store" if axis == 0 else "\nPer day")
    print("Sum:", sales.sum(axis=axis))
    print("Mean:", sales.mean(axis=axis).round(2))
    print("Standard deviation:", sales.std(axis=axis).round(2))
    print("Best day" if axis == 0 else "Best store", sales.argmax(axis=axis) + 1)

# Boolean indexing
limit = np.percentile(sales, 90)
print(f"\n90th percentile: {limit:.2f}")
print("Outliers:", sales[sales > limit])

# Broadcasting
daily_total = sales.sum(axis=1, keepdims=True)
share = sales / daily_total * 100

print("\nStore shares (%) for week 1:")
print(share[:7].round(2))

# Save sales data to CSV
output = Path(__file__).with_name("store_sales.csv")
np.savetxt(output, sales, delimiter=",", fmt="%.2f",
           header="Store_1,Store_2,Store_3,Store_4", comments="")

print("\nSales data saved to store_sales.csv")