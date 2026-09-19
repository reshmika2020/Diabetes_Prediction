# Diabetes Prediction Web Application

A machine learning based web application that predicts diabetes risk from health-related parameters.

The project uses **Python, Flask, Scikit-learn, HTML, CSS, and JavaScript**.

> **Note:** This project is developed for educational and demonstration purposes. It is not a medical diagnosis system.

---

## 📌 Project Overview

The Diabetes Prediction Web Application allows users to:

* Register an account
* Login securely
* Access a dashboard
* Enter health-related information
* Get a diabetes risk prediction
* View the estimated prediction probability
* Logout from the application

The machine learning model is trained using a diabetes dataset and integrated into a Flask web application.

---

## 🚀 Features

### User Features

* User Registration
* User Login
* User Logout
* Dashboard
* Diabetes Prediction
* Prediction Probability
* Responsive Web Interface

### Machine Learning

* Logistic Regression
* StandardScaler
* Train/Test Split
* Accuracy Evaluation
* Classification Report
* Confusion Matrix

### Backend

* Python
* Flask
* Session-based authentication
* JSON-based user storage
* Pickle model loading

### Frontend

* HTML5
* CSS3
* JavaScript
* Responsive design

---

## 🧠 Machine Learning Workflow

The machine learning workflow is:

```text
Dataset
   ↓
Data Preprocessing
   ↓
Feature Selection
   ↓
Train/Test Split
   ↓
StandardScaler
   ↓
Logistic Regression
   ↓
Model Evaluation
   ↓
Save Model
   ↓
Flask Integration
   ↓
Web Prediction
```

---

## 📊 Input Features

The application uses the following input parameters:

| Feature                  | Description                  |
| ------------------------ | ---------------------------- |
| Pregnancies              | Number of pregnancies        |
| Glucose                  | Plasma glucose concentration |
| BloodPressure            | Diastolic blood pressure     |
| SkinThickness            | Skin fold thickness          |
| Insulin                  | Serum insulin                |
| BMI                      | Body Mass Index              |
| DiabetesPedigreeFunction | Diabetes pedigree function   |
| Age                      | Age of the person            |

The model predicts:

```text
0 = Low Risk / No Diabetes Prediction
1 = Higher Risk / Diabetes Prediction
```

---

## 🛠️ Technologies Used

| Technology   | Purpose               |
| ------------ | --------------------- |
| Python       | Programming language  |
| Flask        | Backend web framework |
| Scikit-learn | Machine learning      |
| Pandas       | Data processing       |
| NumPy        | Numerical operations  |
| HTML         | Web page structure    |
| CSS          | Web page styling      |
| JavaScript   | Frontend interaction  |
| JSON         | Local user storage    |
| Google Colab | Model training        |

---

## 📁 Project Structure

```text
Diabetes_Prediction/
│
├── app.py
├── model.pkl
├── scaler.pkl
├── users_example.json
├── requirements.txt
├── README.md
├── .gitignore
│
├── templates/
│   ├── login.html
│   ├── register.html
│   ├── dashboard.html
│   └── prediction.html
│
└── static/
    ├── css/
    │   └── style.css
    │
    └── js/
        └── script.js
```

The project intentionally does **not** use:

* `database.db`
* SQLite
* Flask-SQLAlchemy
* SQLAlchemy

User registration data is stored locally in `users.json`.

---

# 💻 Installation

## 1. Clone the repository

Open PowerShell or Command Prompt:

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

Then:

```bash
cd Diabetes_Prediction
```

---

## 2. Create a virtual environment

```bash
python -m venv venv
```

---

## 3. Activate the virtual environment

### Windows PowerShell

```powershell
venv\Scripts\activate
```

You should see:

```text
(venv)
```

---

## 4. Install dependencies

```bash
pip install -r requirements.txt
```

---

## 5. Create `users.json`

Create a file named:

```text
users.json
```

and put:

```json
[]
```

inside it.

This file is intentionally excluded from GitHub using `.gitignore`.

---

## 6. Run the application

```bash
python app.py
```

The Flask server should start at:

```text
http://127.0.0.1:5000
```

Open the address in your browser.

---

# 🔐 Application Flow

```text
Register
   ↓
Login
   ↓
Dashboard
   ↓
Start Prediction
   ↓
Enter Health Parameters
   ↓
Machine Learning Model
   ↓
Prediction
   ↓
Probability Result
```

---

# 🤖 Model Training

The model was trained using Google Colab.

The training process includes:

```python
train_test_split()
StandardScaler()
LogisticRegression()
accuracy_score()
classification_report()
confusion_matrix()
```

The trained files are:

```text
model.pkl
scaler.pkl
```

`model.pkl` contains the trained machine learning model.

`scaler.pkl` contains the preprocessing scaler used during model training.

Both must correspond to the same training pipeline.

---

# 📈 Model Evaluation

The model is evaluated using:

* Accuracy
* Precision
* Recall
* F1-score
* Confusion Matrix

The exact accuracy depends on the dataset, preprocessing, train/test split, and model configuration used during training.

---

# 🖥️ Application Pages

## Login

Users can enter their email and password.

## Register

New users can create an account.

## Dashboard

Users can access the diabetes prediction system.

## Prediction

Users enter the required health parameters and receive the model's prediction.

---

# ⚠️ Disclaimer

This application is intended for educational and demonstration purposes only.

The prediction generated by the machine learning model should not be considered a medical diagnosis or a substitute for professional medical advice.

For medical concerns, consult a qualified healthcare professional.

---

# 👩‍💻 Author

**Reshmika**

Diabetes Prediction Machine Learning Web Application

---

# ⭐ Future Improvements

Possible future improvements include:

* Improved machine learning models
* Model comparison
* Interactive charts
* Prediction history
* Admin dashboard
* Better authentication
* Cloud deployment
* Improved data preprocessing
* REST API
* Docker support

---

## 📄 License

This project is intended for educational purposes.
