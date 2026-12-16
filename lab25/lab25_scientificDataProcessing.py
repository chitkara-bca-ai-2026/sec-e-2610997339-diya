import numpy as np

print("=" * 50)
print("      Scientific Data Processing with NumPy")
print("=" * 50)

n=int(input("how many readings you want to enter? "))
reading = []
for i in range(1,n+1):
    reading.append(float(input(f"Enter reading {i}: ")))

arr=np.array(reading)

print("\n--- Array Details ---")
print("original array:", arr)
print("Dimensions(ndim):", arr.ndim)
print("Shape:", arr.shape)
print("Total Items (size):", arr.size)
print("Data Type (dtype):", arr.dtype)
print("baseline (Zeros):", np.zeros(n))


print("\n--- Adjust Reading ---")
add_val=float(input("enter adjustment value to add(e.g.,2.5): "))
mul_val=float(input("enter adjustment value to multiply(e.g.,1.5): "))

print("\n--- Adjusted Arrays ---")
print(f" after adding {add_val}:", arr + add_val)
print(f"After multiplying by {mul_val}:", arr * mul_val)
print("=" * 50)

