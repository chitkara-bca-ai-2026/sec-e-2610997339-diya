import pandas as pd

# Title Banner
print("=" * 50)
print("            STATISTICAL DATA ANALYSIS             ")
print("=" * 50)

# 1. Load the CSV Dataset
df = pd.read_csv(r".\Python\lab30\campus_sales.csv")

print("\n--- Dataset ---")
print(df.to_string(index=False))

# 2. Calculate Mean, Maximum & Minimum for Units_Sold and Revenue
print("\n--- Numerical Column Statistics ---")
for col in ["Units_Sold", "Revenue"]:
    mean_val = df[col].mean()
    max_val = df[col].max()
    min_val = df[col].min()
    print(f"{col} -> Mean: {mean_val:.2f} | Max: {max_val} | Min: {min_val}")

# 3. Ask user to select a column & display Highest / Lowest records
col_choice = input("\nSelect column (Units_Sold / Revenue): ").strip()

if col_choice in ["Units_Sold", "Revenue"]:
    mean_sel = df[col_choice].mean()
    max_sel = df[col_choice].max()
    min_sel = df[col_choice].min()

    print(f"\n--- Summary for '{col_choice}' ---")
    print(f"Mean Value   : {mean_sel:.2f}")
    print(f"Maximum Value: {max_sel}")
    print(f"Minimum Value: {min_sel}")

    max_idx = df[col_choice].idxmax()
    min_idx = df[col_choice].idxmin()

    print("\n--- Record with Highest Value ---")
    print(df.loc[max_idx].to_string())

    print("\n--- Record with Lowest Value ---")
    print(df.loc[min_idx].to_string())
else:
    print("Invalid column selection. Please choose 'Units_Sold' or 'Revenue'.")

print("=" * 50)