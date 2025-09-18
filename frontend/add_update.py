import streamlit as st
import requests
from datetime import datetime

API_URL = "http://localhost:8000"

def add_update_tab():
    selected_date = st.date_input("Enter Date", datetime(2024, 9, 30), key="date_input", help="Select the date for the expense entry.", label_visibility="visible", format="YYYY-MM-DD")
    response = requests.get(f"{API_URL}/expenses/{selected_date}")
    if response.status_code == 200:
        existing_expenses = response.json()
        st.write("Existing Expenses:", existing_expenses)
    else:
        st.error("Failed to fetch expenses.")
        existing_expenses = []

    categories = ["Food", "Transport", "Utilities", "Entertainment", "Groceries", "Other"]

    with st.form(key="expense_form"):
        col1, col2, col3 = st.columns(3)
        with col1:
            st.text("Ammount")
        with col2:
            st.text("Category")
        with col3:
            st.text("Notes")
        
        expenses = []
        for expense in range(5):
            if expense < len(existing_expenses):
                default_amount = existing_expenses[expense]["amount"]
                default_category = existing_expenses[expense]["category"]
                default_notes = existing_expenses[expense]["notes"]
            else:
                default_amount = 0.0
                default_category = categories[0]
                default_notes = ""

            col1, col2, col3 = st.columns(3)
            with col1:
                amount_input = st.number_input(label="Amount", min_value=0.0, value=default_amount, step=1.0, key=f"amount_{expense}", label_visibility="collapsed", help="Enter the amount spent.")
            with col2:
                category_input = st.selectbox(label="Category", options=categories, index=categories.index(default_category), key=f"category_{expense}", label_visibility="collapsed", help="Select the expense category.")
            with col3:
                notes_input = st.text_input(label="Notes", value=default_notes, key=f"notes_{expense}", label_visibility="collapsed", help="Add any additional notes about the expense.")

            expenses.append({
                "amount": amount_input,
                "category": category_input,
                "notes": notes_input
            })
        submit_button = st.form_submit_button(label="Submit")
        if submit_button:
            filtered_expenses = [exp for exp in expenses if exp["amount"] > 0]
            response = requests.post(f"{API_URL}/expenses/{selected_date}", json={"expenses": filtered_expenses})
            if response.status_code == 200:
                st.success("Expenses updated successfully!")
            else:
                st.error("Failed to update expenses.")