import streamlit as st
import requests

currencies = ["USD", "EUR", "GBP", "NGN", "INR", "CAD"]

st.title("Currency Converter")

source_currency = st.selectbox("What do you want to convert from:", currencies)
amount = st.number_input("Enter amount you want to convert:", min_value=0.0, format="%.2f")
target_currency = st.selectbox("What are you converting to:", currencies)

if st.button("Convert"):
    if source_currency == target_currency:
        st.warning("Please select two different currencies!")
    if not amount:
        st.warning("Please input an amount!")
    else:
        url = f"https://api.frankfurter.app/latest?amount={amount}&from={source_currency}&to={target_currency}"
        response = requests.get(url)
        if response.status_code == 200:
            data = response.json()
            converted_amount = data["rates"][target_currency]
            st.caption(f"Exchange rate as of {data['date']}")
            st.success(f"{amount} {source_currency} = {converted_amount:.2f} {target_currency}")
        else:
                st.error("Failed to fetch exchange rate.")