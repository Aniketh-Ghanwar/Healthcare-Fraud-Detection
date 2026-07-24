# 🏥 Healthcare Fraud Detection using Machine Learning

A web-based application that predicts fraudulent healthcare claims using a Machine Learning model integrated with a Flask web framework. The system provides secure user authentication and an intuitive interface for healthcare fraud prediction.

---

## 📖 Overview

Healthcare fraud leads to significant financial losses every year. This project aims to assist in identifying potentially fraudulent healthcare claims using Machine Learning. Users can securely log in, enter healthcare claim details, and receive an instant prediction indicating whether a claim is likely to be fraudulent.

---

## ✨ Features

- 🔐 User Registration and Login
- 🔒 Password Hashing for Secure Authentication
- 🤖 Machine Learning-Based Fraud Prediction
- 📊 Prediction Result Dashboard
- 🌐 Flask Web Application
- 📱 Clean and Responsive User Interface

---

## 🛠️ Tech Stack

### Programming Language
- Python

### Web Framework
- Flask

### Machine Learning
- Scikit-learn
- Pandas
- NumPy

### Frontend
- HTML5
- CSS3
- JavaScript

### Data Storage
- Excel (Current Implementation)

---

## 📂 Project Structure

```
Healthcare-Fraud-Detection/
│
├── app.py
├── requirements.txt
├── README.md
├── LICENSE
├── .gitignore
│
├── database/
│   └── users.xlsx
│
├── dataset/
│   └── medicare_fraud_dataset.csv
│
├── docs/
│   ├── Project_Report.docx
│   ├── Abstract.docx
│   ├── IEEE_Base_Paper.pdf
│   └── First_Review.docx
│
├── models/
│   └── fraud_detection_model.pkl
│
├── notebooks/
│   └── model_training.ipynb
│
├── screenshots/
│
├── static/
│   └── images/
│
└── templates/
    ├── index.html
    ├── login.html
    ├── register.html
    ├── predict.html
    ├── result.html
    └── dashboard.html
```

---

## ⚙️ Installation

### Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/Healthcare-Fraud-Detection.git
```

### Navigate to the project folder

```bash
cd Healthcare-Fraud-Detection
```

### Install dependencies

```bash
pip install -r requirements.txt
```

### Run the application

```bash
python app.py
```

### Open in your browser

```
http://127.0.0.1:5000
```

---

## 📊 Machine Learning Workflow

```
Healthcare Claim Data
          │
          ▼
Data Preprocessing
          │
          ▼
Feature Engineering
          │
          ▼
Logistic Regression Model
          │
          ▼
Fraud Prediction
          │
          ▼
Result Displayed in Flask Application
```

---

## 📸 Application Screenshots

### 🏠 Home Page

![Home Page](screenshots/Home_Page.png)

---

### 🔐 Login Page

![Login Page](screenshots/Login_Page.png)

---

### 👤 Registration Page

![Registration Page](screenshots/Register.png)

---

### 📝 Data Input Page

![Data Input Page](screenshots/Data_Input_Page.png)

---

### 📊 Result Page

![Result Page](screenshots/Result.png)

---

### 📈 Classification Report

![Classification Report](screenshots/Classification_Report.png)

---

### 📉 Model Evaluation Metrics

![Model Evaluation Metrics](screenshots/Model_Evaluation_Metric.png)

---

## 🚀 Future Improvements

- Replace Excel with SQLite/MySQL
- Deploy the application to Render or Railway
- Add Explainable AI (SHAP/LIME)
- Improve UI using Bootstrap
- Add Admin Dashboard
- REST API Integration
- User Activity Logs

---

## 📚 References

- Scikit-learn Documentation
- Flask Documentation
- IEEE Research Papers on Healthcare Fraud Detection

---

## 👥 Team Members

This project was developed as a final-year academic project by:

- Aniketh Ghanwar
- B. Sailu
- B. Yashwanth
- Deepak

---

## 👨‍💻 Author

**Aniketh Ghanwar**

GitHub: https://github.com/Aniketh-Ghanwar

LinkedIn: https://www.linkedin.com/in/aniketh-ghanwar-a63933278

---

## 📄 License

This project is licensed under the MIT License. See the **LICENSE** file for details.
