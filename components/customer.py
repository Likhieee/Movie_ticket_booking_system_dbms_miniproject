import streamlit as st
from db.db_connection import execute_query, fetch_data
from queries.sql_queries import INSERT_CUSTOMER, SELECT_CUSTOMERS

def customer_section():
    st.header("Customer Management")
    st.subheader("Register Customer")
    name = st.text_input("Customer Name")
    email = st.text_input("Email")
    if st.button("Register Customer"):
        if name and email:
            execute_query(INSERT_CUSTOMER, (name, email))
            st.success("Customer added.")
    st.subheader("Customers List")
    for c in fetch_data(SELECT_CUSTOMERS):
        st.write(f"{c['Cust_id']}: {c['Name']} ({c['Email_id']})")
