import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("Myntra_Cleaned.csv")

# Summary statistics
print("Summary Statistics:")
print(df.describe())

# 1. Histogram: Price distribution
df["OriginalPrice (in Rs)"].hist()
plt.title("Distribution of Original Prices")
plt.xlabel("Price (Rs)")
plt.ylabel("Number of Products")
plt.show()

# 2. Bar graph: Products in each category
df["Category"].value_counts().plot(kind="bar")
plt.title("Products by Category")
plt.xlabel("Category")
plt.ylabel("Number of Products")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# 3. Box plot: Price outliers
# Boxplot using IQR method

Q1 = df["OriginalPrice (in Rs)"].quantile(0.25)
Q3 = df["OriginalPrice (in Rs)"].quantile(0.75)

IQR = Q3 - Q1

lower = Q1 - 1.5 * IQR
upper = Q3 + 1.5 * IQR

print("Q1:", Q1)
print("Q3:", Q3)
print("IQR:", IQR)
print("Lower Bound:", lower)
print("Upper Bound:", upper)

# Detect outliers
outliers = df[
    (df["OriginalPrice (in Rs)"] < lower) |
    (df["OriginalPrice (in Rs)"] > upper)
]

print("Number of outliers:", len(outliers))

# Display boxplot
sns.boxplot(x=df["OriginalPrice (in Rs)"])
plt.title("Price Outliers Using IQR")
plt.show()

# 4. Scatter plot: Original price vs discount price
data = df.dropna(subset=["OriginalPrice (in Rs)", "DiscountPrice (in Rs)"])
plt.scatter(data["OriginalPrice (in Rs)"],
            data["DiscountPrice (in Rs)"])
plt.title("Original Price vs Discount Price")
plt.xlabel("Original Price (Rs)")
plt.ylabel("Discount Price (Rs)")
plt.show()

# 5. Average price by category
print("\nAverage price by category:")
print(df.groupby("Category")["OriginalPrice (in Rs)"].mean())

# 6. Line graph: Average price by category
df.groupby("Category")["OriginalPrice (in Rs)"].mean().plot(kind="line", marker="o")
plt.title("Average Price by Category")
plt.ylabel("Average Price (Rs)")
plt.show()

# 7. Pie chart: Top 5 categories
df["Category"].value_counts().head(5).plot(
    kind="pie"
)
plt.title("Top 5 Product Categories")
plt.ylabel("")
plt.show()
