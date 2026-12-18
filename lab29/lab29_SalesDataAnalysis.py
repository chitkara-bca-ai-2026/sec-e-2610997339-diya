import pandas as pd

print("=" * 50)
print("                SALES DATA ANALYSIS               ")
print("=" * 50)

# 1. Load the Sales CSV Dataset
df = pd.read_csv(r".\Python\lab29\Sale_Data.csv")

print("\n--- 1. All Sales Transactions ---")
print(df.to_string(index=False))

print(f"\nDataset Shape: {df.shape}")
print("First 5 Rows :")
print(df.head(5).to_string(index=False))

# 2. Filter by Minimum Amount
min_amt = float(input("\nEnter minimum amount to filter: "))

print(f"\n--- 2. Transactions with Amount > {min_amt:.2f} ---")
amt_filtered = df[df["Amount"] > min_amt]
print(amt_filtered.to_string(index=False))
print(f"Total Matching Records: {len(amt_filtered)}")

# 3. Filter by City & Amount (Combined Condition)
city = input("\nEnter city name to filter: ")

print(f"\n--- 3. Transactions in '{city}' with Amount > {min_amt:.2f} ---")
combined_filtered = df[(df["City"] == city) & (df["Amount"] > min_amt)]
print(combined_filtered.to_string(index=False))
print(f"Total Matching Records: {len(combined_filtered)}")

print("=" * 50)