import os
import joblib
import pandas as pd
from datetime import datetime
from flask import Flask, render_template, request, session, redirect, url_for, flash

# ── App Configuration ──
app = Flask(__name__)
app.secret_key = 'admit-predict-secret-key-2026'

# ── Load Model & Encoders ──
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

model = joblib.load(os.path.join(BASE_DIR, "model", "admission_model.pkl"))
category_encoder = joblib.load(os.path.join(BASE_DIR, "model", "category_encoder.pkl"))
course_encoder = joblib.load(os.path.join(BASE_DIR, "model", "course_encoder.pkl"))

# ── Load Dataset ──
df = pd.read_csv(os.path.join(BASE_DIR, "dataset", "admission_data.csv"))

# ── Known categories and courses from the encoder ──
CATEGORIES = list(category_encoder.classes_)
COURSES = list(course_encoder.classes_)

# ── Pre-compute model accuracy (from training split) ──
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

df_temp = df.copy()
df_temp["Category"] = category_encoder.transform(df_temp["Category"])
df_temp["Course"] = course_encoder.transform(df_temp["Course"])
X = df_temp.drop("Admission", axis=1)
y = df_temp["Admission"]
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.20, random_state=42)
y_pred = model.predict(X_test)
MODEL_ACCURACY = round(accuracy_score(y_test, y_pred) * 100, 1)


def get_stats():
    """Compute dashboard statistics from the dataset."""
    total = len(df)
    admitted = int(df["Admission"].sum())
    rejected = total - admitted
    admission_rate = round((admitted / total) * 100, 1) if total > 0 else 0
    avg_marks = round(df["Marks12"].mean(), 1)

    # Category breakdown
    category_counts = df["Category"].value_counts().to_dict()
    category_admitted = df[df["Admission"] == 1]["Category"].value_counts().to_dict()

    # Course breakdown
    course_counts = df["Course"].value_counts().to_dict()
    course_admitted = df[df["Admission"] == 1]["Course"].value_counts().to_dict()

    # Scatter data
    scatter = []
    for _, row in df.iterrows():
        scatter.append({
            "marks": int(row["Marks12"]),
            "rank": int(row["EntranceRank"]),
            "admitted": int(row["Admission"])
        })

    return {
        "total_students": total,
        "admitted": admitted,
        "rejected": rejected,
        "admission_rate": admission_rate,
        "avg_marks": avg_marks,
        "model_accuracy": MODEL_ACCURACY,
    }, {
        "admitted": admitted,
        "rejected": rejected,
        "category_counts": category_counts,
        "category_admitted": category_admitted,
        "course_counts": course_counts,
        "course_admitted": course_admitted,
        "scatter": scatter,
    }


# ── Routes ──

@app.route("/")
def dashboard():
    """Dashboard page — stats overview, charts, dataset table."""
    stats, chart_data = get_stats()
    dataset = df.to_dict("records")
    return render_template(
        "dashboard.html",
        active_page="dashboard",
        stats=stats,
        chart_data=chart_data,
        dataset=dataset,
    )


@app.route("/predict", methods=["GET", "POST"])
def predict():
    """Prediction page — form + result."""
    result = None

    if request.method == "POST":
        try:
            marks = float(request.form["marks"])
            rank = int(request.form["rank"])
            category = request.form["category"]
            course = request.form["course"]
            income = int(request.form["income"])

            # Validate inputs
            if not (0 <= marks <= 100):
                flash("Marks must be between 0 and 100.", "error")
                return redirect(url_for("predict"))

            if rank < 1:
                flash("Rank must be a positive number.", "error")
                return redirect(url_for("predict"))

            if income < 0:
                flash("Income cannot be negative.", "error")
                return redirect(url_for("predict"))

            if category not in CATEGORIES:
                flash("Invalid category selected.", "error")
                return redirect(url_for("predict"))

            if course not in COURSES:
                flash("Invalid course selected.", "error")
                return redirect(url_for("predict"))

            # Encode categorical values
            category_encoded = category_encoder.transform([category])[0]
            course_encoded = course_encoder.transform([course])[0]

            # Create input DataFrame
            student = pd.DataFrame([{
                "Marks12": marks,
                "EntranceRank": rank,
                "Category": category_encoded,
                "Course": course_encoded,
                "Income": income,
            }])

            # Predict
            prediction = model.predict(student)[0]
            probability_arr = model.predict_proba(student)[0]
            probability = round(probability_arr[1] * 100, 1)

            result = {
                "admitted": bool(prediction == 1),
                "probability": probability,
                "marks": marks,
                "rank": rank,
                "category": category,
                "course": course,
                "income": income,
            }

            # Store in session history
            if "history" not in session:
                session["history"] = []

            history = session["history"]
            history.append({
                "time": datetime.now().strftime("%d %b %Y, %I:%M %p"),
                "marks": marks,
                "rank": rank,
                "category": category,
                "course": course,
                "income": income,
                "probability": probability,
                "admitted": bool(prediction == 1),
            })
            session["history"] = history  # Reassign to trigger session save

        except ValueError:
            flash("Please enter valid numeric values.", "error")
            return redirect(url_for("predict"))
        except Exception as e:
            flash(f"Prediction failed: {str(e)}", "error")
            return redirect(url_for("predict"))

    return render_template(
        "predict.html",
        active_page="predict",
        result=result,
        categories=CATEGORIES,
        courses=COURSES,
    )


@app.route("/history")
def history():
    """Prediction history page."""
    hist = session.get("history", [])
    return render_template(
        "history.html",
        active_page="history",
        history=hist,
    )


@app.route("/history/clear")
def clear_history():
    """Clear prediction history."""
    session.pop("history", None)
    flash("Prediction history cleared.", "success")
    return redirect(url_for("history"))


# ── Run ──
if __name__ == "__main__":
    app.run(debug=True, port=5000)
