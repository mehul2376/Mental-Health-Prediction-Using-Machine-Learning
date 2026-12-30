
<div align="center">

# 🧠 Mental Health Score Prediction System

### Machine Learning | Python | FastAPI | Pydantic

A Machine Learning-based web application that predicts a mental health score using lifestyle habits and social media usage patterns.

[![Python](https://img.shields.io/badge/Python-3.x-blue?logo=python)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-Backend-009688?logo=fastapi)](https://fastapi.tiangolo.com/)
[![Scikit-learn](https://img.shields.io/badge/Scikit--learn-Machine%20Learning-orange?logo=scikitlearn)](https://scikit-learn.org/)
[![Render](https://img.shields.io/badge/Deployment-Render-46E3B7?logo=render)](https://render.com/)

**🌐 [Live Demo](https://mental-health-prediction-using-machine-qxhn.onrender.com/)**

**💻 [GitHub Repository](https://github.com/mehul2376/Mental-Health-Prediction-Using-Machine-Learning)**

</div>

---

## 📌 About The Project

The Mental Health Score Prediction System is an end-to-end Machine Learning project designed to explore how daily habits, social media usage, sleep patterns, physical activity, and stress levels relate to a predicted mental health score.

Users enter their lifestyle information, and the trained Machine Learning model generates a predicted score through a FastAPI-powered backend.

The project demonstrates how a Machine Learning model can be integrated with a web application and deployed for real-world accessibility.

## ✨ Key Features

- AI/ML-based mental health score prediction.
- Random Forest Regression algorithm.
- Interactive and user-friendly web interface.
- FastAPI-powered prediction API.
- Pydantic-based input validation.
- Real-time prediction results.
- Invalid input and error handling.
- Live web application deployment.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Programming Language |
| Pandas | Data Processing |
| NumPy | Numerical Operations |
| Scikit-learn | Machine Learning |
| Random Forest Regressor | Prediction Algorithm |
| Joblib | Model Saving and Loading |
| FastAPI | Backend API |
| Pydantic | Data Validation |
| HTML | Frontend Structure |
| CSS | Frontend Styling |
| JavaScript | Frontend Functionality |
| Uvicorn | API Server |
| Render | Deployment |

## 🤖 Machine Learning Algorithm

**Random Forest Regression**

Random Forest Regression is used to predict the mental health score based on the input features.

The model uses multiple decision trees and combines their predictions to generate the final regression output.

## 📊 Model Performance

The trained model was evaluated on a held-out dataset using a 70/30 train-test split with `random_state=42`.

| Evaluation Metric | Result |
|---|---:|
| R² Score | **91.53%** |
| MAE | **0.2671** |
| RMSE | **0.3827** |
| Total Dataset Records | **5,000** |
| Test Records | **1,500** |

These metrics represent the model's performance on the evaluated test split.

## 🧪 Testing & Validation

The project underwent targeted model, API, frontend, and syntax testing.

### 1. Machine Learning Testing

- Successfully loaded the trained Joblib model.
- Verified the Random Forest Regression pipeline.
- Verified all 12 expected model input features.
- Compared API prediction with direct model prediction.
- Tested 31 categorical input variations successfully.
- Tested minimum and maximum valid input values.

### 2. FastAPI Testing

| Test Case | Result |
|---|---|
| GET `/` | PASS |
| Valid prediction request | PASS |
| Missing required fields | PASS |
| Invalid categorical values | PASS |
| Out-of-range numeric values | PASS |
| Fractional integer inputs | PASS |
| NaN values | PASS |
| Positive Infinity | PASS |
| Negative Infinity | PASS |

Invalid requests returned HTTP 422, while valid prediction requests returned HTTP 200.

### 3. Frontend Testing

- Verified frontend-to-backend API connectivity.
- Verified all 12 input fields in the request.
- Verified prediction result display.
- Verified fractional age validation.
- Verified fractional daily unlock validation.
- Verified loading, result, and error panel visibility.
- Verified configurable API URL functionality.
- Confirmed invalid fractional inputs send no API request.

### 4. Code Verification

- Python syntax check: PASS
- JavaScript syntax check: PASS
- Targeted regression testing: PASS

**Note:** These results are from the reported development testing environment. Production connectivity against the deployed Render service has not been independently verified.

## 📁 Project Structure

```text
Mental-Health-Prediction-Using-Machine-Learning/
│
├── main.py
├── Mental_health_model.pk1
├── Student Social Media And Mental Health Impact.csv
├── requirements.txt
├── index.html
├── style.css
├── script.js
└── README.md
```

## ⚙️ Installation & Setup

### Step 1: Clone the Repository

```bash
git clone https://github.com/mehul2376/Mental-Health-Prediction-Using-Machine-Learning.git
```

### Step 2: Open Project Folder

```bash
cd Mental-Health-Prediction-Using-Machine-Learning
```

### Step 3: Create Virtual Environment

```bash
python -m venv .venv
```

### Step 4: Activate Virtual Environment

**Windows PowerShell:**

```powershell
.venv\Scripts\Activate.ps1
```

### Step 5: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 6: Run FastAPI Server

```bash
python -m uvicorn main:app --reload
```

### Step 7: Open Application

API URL:

```text
http://127.0.0.1:8000/
```

Swagger API Documentation:

```text
http://127.0.0.1:8000/docs
```

Open `index.html` in your browser or use VS Code Live Server to access the frontend.

## 🔗 API Endpoint

**POST** `/predict`

Example Request:

```json
{
  "age": 21,
  "gender": "Male",
  "country": "India",
  "academic_level": "Undergraduate",
  "most_used_platform": "Instagram",
  "purpose_of_use": "Entertainment",
  "avg_daily_usage_hourse": 5.5,
  "daily_unlocks": 40,
  "study_hours": 4,
  "physical_activity_hours": 1,
  "sleep_hours_per_night": 7.5,
  "stress_level": "Medium"
}
```

Example Response:

```json
{
  "predict_mental_health_score": 6.59
}
```

*The response is an illustrative example. Actual predictions depend on user inputs and the trained model.*

## 🎯 Learning Outcomes

Through this project, I gained practical experience in:

- Machine Learning model development.
- Random Forest Regression.
- Data preprocessing and model evaluation.
- Python backend development.
- FastAPI REST API development.
- Pydantic data validation.
- Frontend and backend integration.
- API testing and error handling.
- Machine Learning model deployment.

## 🎓 Acknowledgement

This project was developed with the help and learning support of **Sheryians AI School**.

The experience helped me strengthen my practical understanding of Python, Machine Learning, FastAPI, Pydantic, and application deployment.

## 👨‍💻 Author

**Mehul Kumar**

- GitHub: [@mehul2376](https://github.com/mehul2376)
- Project: [Mental Health Score Prediction System](https://github.com/mehul2376/Mental-Health-Prediction-Using-Machine-Learning)

---

## ⚠️ Disclaimer

This application is developed for educational and learning purposes. The predicted score is an experimental Machine Learning output and does not represent a medical diagnosis or professional mental health assessment.

---

<div align="center">

### 🚀 Built with Python & Machine Learning

**Learning • Building • Improving**

If you like this project, don't forget to ⭐ the repository!

</div>
