import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score
import joblib

# Load dataset
df = pd.read_csv("WA_Fn-UseC_-HR-Employee-Attrition.csv")

# Select useful columns
columns = [
    "Age",
    "MonthlyIncome",
    "YearsAtCompany",
    "JobSatisfaction",
    "WorkLifeBalance",
    "OverTime",
    "Attrition"
]

df = df[columns]

# Convert Yes/No to numbers
le = LabelEncoder()

df["OverTime"] = le.fit_transform(df["OverTime"])

df["Attrition"] = le.fit_transform(df["Attrition"])

# Features and target
X = df.drop("Attrition", axis=1)

y = df["Attrition"]

# Split data
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

# Train model
model = RandomForestClassifier()

model.fit(X_train, y_train)

# Accuracy
pred = model.predict(X_test)

accuracy = accuracy_score(y_test, pred)

print("Accuracy:", round(accuracy*100, 2), "%")

# Save model
joblib.dump(model, "employee_model.pkl")

print("Model Saved Successfully")