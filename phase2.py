import pandas as pd

# Load dataset
df = pd.read_csv("Myntra Fasion Clothing.csv")

print("Original shape:", df.shape)

# ------------------------------------------------
# 1. Remove duplicate rows
# ------------------------------------------------

print("\nDuplicate rows:", df.duplicated().sum())

df = df.drop_duplicates()

print("Shape after removing duplicates:", df.shape)


# ------------------------------------------------
# 2. Handle missing values
# ------------------------------------------------

# If discount price is missing, use original price
df["DiscountPrice (in Rs)"] = df["DiscountPrice (in Rs)"].fillna(
    df["OriginalPrice (in Rs)"]
)

# If discount offer is missing, assume no discount offer
df["DiscountOffer"] = df["DiscountOffer"].fillna("No Discount")

# If rating is missing, consider it as 0
df["Ratings"] = df["Ratings"].fillna(0)

# If reviews are missing, consider it as 0
df["Reviews"] = df["Reviews"].fillna(0)


# ------------------------------------------------
# 3. Create new features
# ------------------------------------------------

# Discount amount
df["DiscountAmount"] = (
    df["OriginalPrice (in Rs)"] - df["DiscountPrice (in Rs)"]
)

# Discount percentage
df["DiscountPercent"] = (
    df["DiscountAmount"] / df["OriginalPrice (in Rs)"]
) * 100


# ------------------------------------------------
# 4. Check missing values again
# ------------------------------------------------

print("\nMissing values after preprocessing:")
print(df.isnull().sum())


# ------------------------------------------------
# 5. Display new columns
# ------------------------------------------------

print("\nNew columns:")
print(df[[
    "OriginalPrice (in Rs)",
    "DiscountPrice (in Rs)",
    "DiscountAmount",
    "DiscountPercent",
    "Ratings",
    "Reviews"
]].head())


# ------------------------------------------------
# 6. Final shape
# ------------------------------------------------

print("\nFinal shape:", df.shape)