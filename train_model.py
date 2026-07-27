import joblib
import pandas as pd
from sklearn.preprocessing import LabelEncoder
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score

# -----------------------------
# Load Dataset
# -----------------------------
df = pd.read_csv("dataset/admission_data.csv")

# -----------------------------
# Encode Categorical Columns
# -----------------------------
category_encoder = LabelEncoder()
course_encoder = LabelEncoder()

df["Category"] = category_encoder.fit_transform(df["Category"])
df["Course"] = course_encoder.fit_transform(df["Course"])

# -----------------------------
# Features and Target
# -----------------------------
X = df.drop("Admission", axis=1)
y = df["Admission"]

# -----------------------------
# Split Dataset
# -----------------------------
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42
)

print("Training Records :", len(X_train))
print("Testing Records  :", len(X_test))

# -----------------------------
# Train Model
# -----------------------------
model = RandomForestClassifier(random_state=42)

model.fit(X_train, y_train)

print("\nModel Trained Successfully!")

# -----------------------------
# Make Predictions
# -----------------------------
y_pred = model.predict(X_test)

print("\nActual Values")
print(y_test.values)

print("\nPredicted Values")
print(y_pred)

# -----------------------------
# Model Accuracy
# -----------------------------
accuracy = accuracy_score(y_test, y_pred)

print(f"\nModel Accuracy : {accuracy * 100:.2f}%")

# -----------------------------
# Save Model
# -----------------------------
joblib.dump(model, "model/admission_model.pkl")

print("\nModel saved successfully!")

joblib.dump(category_encoder, "model/category_encoder.pkl")
joblib.dump(course_encoder, "model/course_encoder.pkl")

print("Encoders saved successfully!")