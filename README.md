# 🎓 College Admission Prediction System

A professional machine learning-powered web dashboard that predicts college admission chances based on student details like marks, entrance rank, category, course, and family income.

![Python](https://img.shields.io/badge/Python-3.8+-blue?logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-3.x-green?logo=flask&logoColor=white)
![scikit-learn](https://img.shields.io/badge/scikit--learn-ML-orange?logo=scikit-learn&logoColor=white)

---

## ✨ Features

- **📊 Analytics Dashboard** — Interactive charts (doughnut, bar, scatter) with dataset stats
- **🔮 Admission Predictor** — Enter student details and get admission probability with animated gauge
- **📋 Prediction History** — Track all predictions made during the session
- **🎨 Premium Dark UI** — Glassmorphism theme with smooth animations
- **📱 Responsive** — Works on desktop, tablet, and mobile

---

## 🛠️ Tech Stack

| Technology | Purpose |
|-----------|---------|
| Python 3 | Backend language |
| Flask | Web framework |
| scikit-learn | Machine Learning (Random Forest) |
| pandas | Data processing |
| Chart.js | Interactive charts |
| HTML/CSS/JS | Frontend UI |

---

## 🚀 Setup Instructions

### Prerequisites

- **Python 3.8+** installed on your system
- **pip** (comes with Python)
- **Git** (to clone the repository)

### Step 1 — Clone the Repository

```bash
git clone <your-repo-url>
cd CollegeAdmissionPrediction
```

### Step 2 — Create a Virtual Environment

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**macOS / Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### Step 3 — Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4 — Train the Model

> ⚠️ You must train the model before running the app for the first time.

```bash
python train_model.py
```

This will create the following files inside the `model/` folder:
- `admission_model.pkl` — Trained Random Forest model
- `category_encoder.pkl` — Label encoder for Category
- `course_encoder.pkl` — Label encoder for Course

### Step 5 — Run the Application

```bash
python app.py
```

Open your browser and go to: **http://127.0.0.1:5000**

---

## 📁 Project Structure

```
CollegeAdmissionPrediction/
├── app.py                  # Flask web application
├── train_model.py          # Model training script
├── predict.py              # Standalone prediction script
├── requirements.txt        # Python dependencies
├── README.md               # This file
├── .gitignore              # Git ignore rules
├── dataset/
│   └── admission_data.csv  # Training dataset
├── model/
│   ├── admission_model.pkl # Trained model (generated)
│   ├── category_encoder.pkl# Category encoder (generated)
│   └── course_encoder.pkl  # Course encoder (generated)
├── static/
│   └── style.css           # Premium dark theme stylesheet
└── templates/
    ├── base.html           # Base layout with sidebar
    ├── dashboard.html      # Dashboard with charts
    ├── predict.html        # Prediction form + result
    └── history.html        # Prediction history
```

---

## 📊 Dataset Features

| Feature | Description | Type |
|---------|-------------|------|
| Marks12 | 12th class percentage | Numeric (0-100) |
| EntranceRank | Entrance exam rank | Numeric |
| Category | Student category | Categorical (General, OBC, SC, ST, EWS) |
| Course | Desired course | Categorical (CSE, IT, ECE, Mechanical, Civil, EEE) |
| Income | Annual family income (₹) | Numeric |
| Admission | Admission result | Binary (1 = Admitted, 0 = Rejected) |

---

## 📸 Pages

| Page | URL | Description |
|------|-----|-------------|
| Dashboard | `/` | Stats overview, charts, dataset table |
| Predict | `/predict` | Admission prediction form |
| History | `/history` | Past prediction records |

---

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/my-feature`)
3. Commit your changes (`git commit -m "Add my feature"`)
4. Push to the branch (`git push origin feature/my-feature`)
5. Open a Pull Request

---

## 📄 License

This project is for educational purposes.

---

Made with ❤️ using Python & Flask
