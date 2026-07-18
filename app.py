import streamlit as st
import pandas as pd
import joblib

# Load trained model
model = joblib.load("coffee_shop_model.pkl")

st.set_page_config(page_title="Coffee Shop Purchase Prediction", page_icon="☕")

st.title("☕ Coffee Shop Purchase Prediction")
st.write("Enter customer details below to predict whether the purchase is High Value or Normal.")

# Input fields
age = st.number_input("Age", 18, 70, 25)

gender = st.selectbox("Gender", ["Male", "Female"])

visit_day = st.selectbox(
    "Visit Day",
    ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
)

visit_time = st.selectbox(
    "Visit Time",
    ["Morning", "Afternoon", "Evening"]
)

membership = st.selectbox("Membership", ["Yes", "No"])

beverage = st.selectbox(
    "Beverage",
    ["Coffee", "Latte", "Cappuccino", "Espresso", "Mocha", "Tea"]
)

food_item = st.selectbox(
    "Food Item",
    ["Muffin", "Brownie", "Cookie", "Sandwich", "Cake", "None"]
)

quantity = st.number_input("Quantity", 1, 10, 1)

unit_price = st.number_input("Unit Price", 50.0, 500.0, 150.0)

total_bill = st.number_input("Total Bill", 50.0, 5000.0, 300.0)

payment_method = st.selectbox(
    "Payment Method",
    ["Cash", "Card", "UPI"]
)

discount = st.number_input("Discount (%)", 0, 50, 0)

seating = st.selectbox(
    "Seating",
    ["Dine-in", "Takeaway"]
)

customer_rating = st.slider("Customer Rating", 1, 5, 4)

# Manual encoding (must match training labels)
gender = {"Female": 0, "Male": 1}[gender]
visit_day = {
    "Friday": 0,
    "Monday": 1,
    "Saturday": 2,
    "Sunday": 3,
    "Thursday": 4,
    "Tuesday": 5,
    "Wednesday": 6,
}[visit_day]

visit_time = {
    "Afternoon": 0,
    "Evening": 1,
    "Morning": 2,
}[visit_time]

membership = {"No": 0, "Yes": 1}[membership]

beverage = {
    "Cappuccino": 0,
    "Coffee": 1,
    "Espresso": 2,
    "Latte": 3,
    "Mocha": 4,
    "Tea": 5,
}[beverage]

food_item = {
    "Brownie": 0,
    "Cake": 1,
    "Cookie": 2,
    "Muffin": 3,
    "None": 4,
    "Sandwich": 5,
}[food_item]

payment_method = {
    "Card": 0,
    "Cash": 1,
    "UPI": 2,
}[payment_method]

seating = {
    "Dine-in": 0,
    "Takeaway": 1,
}[seating]

# Prediction
if st.button("Predict Purchase Category", use_container_width=True):

    input_data = pd.DataFrame([[
        10001,
        age,
        gender,
        visit_day,
        visit_time,
        membership,
        beverage,
        food_item,
        quantity,
        unit_price,
        total_bill,
        payment_method,
        discount,
        seating,
        customer_rating
    ]], columns=[
        "Customer_ID",
        "Age",
        "Gender",
        "Visit_Day",
        "Visit_Time",
        "Membership",
        "Beverage",
        "Food_Item",
        "Quantity",
        "Unit_Price",
        "Total_Bill",
        "Payment_Method",
        "Discount",
        "Seating",
        "Customer_Rating"
    ])

    prediction = model.predict(input_data)[0]

    if prediction == 1:
        st.success("✅ High Value Purchase")
    else:
        st.warning("ℹ️ Normal Purchase")