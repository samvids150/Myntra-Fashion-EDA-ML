import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# Load cleaned dataset
df = pd.read_csv("Myntra_Cleaned.csv")

# Select numerical columns
num = df[[
    "OriginalPrice (in Rs)",
    "DiscountPrice (in Rs)",
    "DiscountAmount",
    "DiscountPercent",
    "Ratings",
    "Reviews"
]]

# Correlation matrix
print("Correlation Matrix:")
print(num.corr())

# Heatmap
sns.heatmap(num.corr(), annot=True, cmap="coolwarm", fmt=".2f")
plt.title("Correlation Heatmap")
plt.tight_layout()
plt.show()

# Average values
print("\nAverage Original Price:",
      df["OriginalPrice (in Rs)"].mean())

print("Average Discount Price:",
      df["DiscountPrice (in Rs)"].mean())

print("Average Rating:", df["Ratings"].mean())

print("\nPhase 4 Completed!")
