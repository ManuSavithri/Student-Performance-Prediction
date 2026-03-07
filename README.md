# 🎓 Student Performance Predictor

An end-to-end Machine Learning project that predicts whether a student is **at risk of failing** based on demographic and academic attributes.

The model is trained using the **Students Performance Dataset** from Kaggle and deployed through an interactive **Streamlit web application**.

---

## 🚀 Project Overview

Early identification of students at risk can help educators provide targeted academic support.

This project builds a **machine learning pipeline** that:

* Processes categorical student attributes
* Predicts pass/fail risk
* Provides probability-based predictions
* Deploys the model through an interactive web app

---

## 🧠 Machine Learning Pipeline

The workflow includes:

1. **Data Analysis**

   * Exploratory Data Analysis (EDA)
   * Feature understanding
   * Correlation analysis

2. **Data Preprocessing**

   * Handling categorical variables
   * One-Hot Encoding
   * Feature scaling

3. **Model Training**

   * Logistic Regression
   * Decision Tree
   * Model evaluation and comparison

4. **Threshold Optimization**

   * Adjusting classification threshold
   * Improving detection of at-risk students

5. **Model Deployment**

   * Saved trained pipeline (`model.pkl`)
   * Built an interactive Streamlit interface

---

## 📊 Model Performance

| Metric                  | Score |
| ----------------------- | ----- |
| Accuracy                | 0.79  |
| ROC-AUC                 | ~0.80 |
| Recall (Fail Detection) | 0.67  |

The threshold was tuned to **prioritize detection of at-risk students**.

---

## 🖥️ Streamlit Application

The web application allows users to:

* Enter student demographic data
* Predict pass/fail probability
* Identify students at academic risk

Run the app:

```
streamlit run app/app.py
```

---

## 📁 Project Structure

```
student-performance-risk-predictor
│
├── app
│   └── app.py
│
├── data
│   └── StudentsPerformance.csv
│
├── models
│   ├── model.pkl
│   └── config.json
│
├── notebooks
│   └── 01_eda_and_training.ipynb
│
├── src
│   ├── preprocess.py
│   └── train.py
│
├── requirements.txt
└── README.md
```

---

## 🛠️ Tech Stack

* Python
* Pandas
* Scikit-Learn
* Streamlit
* Matplotlib
* Seaborn

---

## 📦 Installation

Clone the repository:

```
git clone https://github.com/yourusername/student-performance-risk-predictor.git
cd student-performance-risk-predictor
```

Install dependencies:

```
pip install -r requirements.txt
```

Run the application:

```
streamlit run app/app.py
```
<img width="826" height="848" alt="image" src="https://github.com/user-attachments/assets/98005aab-91ec-43e1-97cf-f8bb4f00a61c" />

