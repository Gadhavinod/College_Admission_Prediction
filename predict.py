import joblib
import pandas as pd

# Load saved model and encoders
model = joblib.load("model/admission_model.pkl")
category_encoder = joblib.load("model/category_encoder.pkl")
course_encoder = joblib.load("model/course_encoder.pkl")

# Example student details
marks = 90
rank = 1000
category = "OBC"
course = "CSE"
income = 250000

# Convert text to numbers
category_encoded = category_encoder.transform([category])[0]
course_encoded = course_encoder.transform([course])[0]

# Create DataFrame with the same column names used during training
student = pd.DataFrame([{
    "Marks12": marks,
    "EntranceRank": rank,
    "Category": category_encoded,
    "Course": course_encoded,
    "Income": income
}])

# Make prediction
prediction = model.predict(student)

# Predict probability
probability = model.predict_proba(student)

print("Prediction:", "Admission Possible" if prediction[0] == 1 else "Admission Unlikely")
print(f"Admission Probability: {probability[0][1] * 100:.2f}%")