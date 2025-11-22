import streamlit as st
from db.db_connection import execute_query, fetch_data
from queries.sql_queries import INSERT_MOBILE, SELECT_CUSTOMERS, SELECT_MOBILES

def mobile_section():
    st.header("Mobile Numbers")
    st.subheader("Add a Mobile Number")
    customers = fetch_data(SELECT_CUSTOMERS)
    cust_id = st.selectbox("Customer", [c['Cust_id'] for c in customers], format_func=lambda x: next(c['Name'] for c in customers if c['Cust_id']==x))
    num = st.text_input("Mobile Number")
    if st.button("Add Mobile Number"):
        if num:
            execute_query(INSERT_MOBILE, (cust_id, num))
            st.success("Mobile number added.")
    st.subheader("Numbers List")
    for m in fetch_data(SELECT_MOBILES):
        st.write(f"Customer {m['Cust_id']}: {m['Mobile_number']}")
