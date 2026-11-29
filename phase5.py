
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, confusion_matrix
from sklearn.preprocessing import StandardScaler

df = pd.read_csv("Myntra_Cleaned.csv")

# Create popularity column
df["Popularity"] = 0
df.loc[df["Reviews"] > df["Reviews"].median(), "Popularity"] = 1

# Select input and output
X = df[["OriginalPrice (in Rs)", "DiscountPrice (in Rs)",
        "Ratings", "DiscountPercent"]]
y = df["Popularity"]

# Take sample to make training faster
data = pd.concat([X, y], axis=1).sample(n=20000, random_state=42)
X = data.drop("Popularity", axis=1)
y = data["Popularity"]

# Split data
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Scale data for Logistic Regression
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

# Create models
models = {
    "Logistic Regression": LogisticRegression(),
    "Decision Tree": DecisionTreeClassifier(),
    "Random Forest": RandomForestClassifier()
}

# Train and compare models
for name, model in models.items():

    if name == "Logistic Regression":
        model.fit(X_train_scaled, y_train)
        prediction = model.predict(X_test_scaled)
    else:
        model.fit(X_train, y_train)
        prediction = model.predict(X_test)

    print("\n", name)
    print("Accuracy:", accuracy_score(y_test, prediction))
    print("Precision:", precision_score(y_test, prediction, zero_division=0))
    print("Recall:", recall_score(y_test, prediction, zero_division=0))
    print("F1 Score:", f1_score(y_test, prediction, zero_division=0))
    print("Confusion Matrix:\n", confusion_matrix(y_test, prediction))

print("\nPhase 5 Completed!")
