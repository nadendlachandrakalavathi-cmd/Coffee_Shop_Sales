# ☕ Coffee Shop Sales Analysis and Customer Purchase Prediction

## 📖 Introduction

The **Coffee Shop Sales Analysis and Customer Purchase Prediction** project uses machine learning to analyze customer purchasing behavior and classify purchases as **High Value** or **Normal**. The project includes data preprocessing, exploratory data analysis (EDA), model training, and an interactive Streamlit web application for real-time predictions.

---

## 🎯 Objectives

- Analyze coffee shop sales data.
- Identify customer purchasing patterns.
- Build a machine learning model for purchase prediction.
- Evaluate model performance using standard metrics.
- Develop a user-friendly Streamlit web application.

---

## 📂 Project Files

```
Coffee-Shop-Sales-Analysis/
│── app.py
│── coffee_shop_model.pkl
│── coffee_shop_sales_dataset_10000.csv
│── Coffee_Shop_EDA_Model_Training.ipynb
│── requirements.txt
│── README.md
```

---

## 📊 Dataset Information

- Total Records: **10,000**
- Features: **15**
- Target Variable: **Purchase_Category**

### Features

- Customer_ID
- Age
- Gender
- Visit_Day
- Visit_Time
- Membership
- Beverage
- Food_Item
- Quantity
- Unit_Price
- Total_Bill
- Payment_Method
- Discount
- Seating
- Customer_Rating
- Purchase_Category

---

## 🛠 Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Scikit-learn
- Streamlit
- Joblib

---

## 🤖 Machine Learning

### Algorithm Used

**Random Forest Classifier**

### Model Evaluation

- Accuracy
- Precision
- Recall
- F1-Score
- Confusion Matrix

---

## 📈 Project Workflow

```
Dataset
   │
   ▼
Data Cleaning
   │
   ▼
Exploratory Data Analysis (EDA)
   │
   ▼
Feature Encoding
   │
   ▼
Train-Test Split
   │
   ▼
Random Forest Classifier
   │
   ▼
Model Evaluation
   │
   ▼
Save Model (.pkl)
   │
   ▼
Streamlit Web Application
```

---

## 🚀 How to Run the Project
### Install Required Libraries

```bash
pip install -r requirements.txt
```

### Run the Application

```bash
streamlit run app.py
```

---

## ✨ Application Features

- Predicts customer purchase category
- Displays prediction probability
- Simple and responsive user interface
- Fast real-time prediction
- Suitable for demonstration and learning

---

## 📌 Future Scope

- Sales forecasting
- Customer segmentation
- Personalized product recommendations
- Inventory demand prediction
- Power BI dashboard integration
- Cloud deployment

---

## 👨‍💻 Author

NADENDLA CHANDRA KALAVATHI

B.Sc. Computer Science
Andhra Loyola College.

---

## 📜 License

This project is developed for **educational purposes only**.