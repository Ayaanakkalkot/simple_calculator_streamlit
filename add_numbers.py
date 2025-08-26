import streamlit as st
import traceback

st.set_page_config(
    page_title="Simple calculator",
    page_icon="✨",
    layout="wide"
)

st.title("Simple Calculator.")
st.header("You can perform Four operations - Add, Sub, Mul, Divide.")
st.markdown("### Choose the following options in the Select operation dropdown.")

operation = st.sidebar.selectbox("Select operation", ["Add numbers", "Subtract", "Multiply", "Divide"])

num1 = st.number_input("Enter first number", value=0)
num2 = st.number_input("Enter second number", value=0)

if st.button("Calculate"):
    try:
        if operation == "Add numbers":
            result = num1 + num2
            st.success(f"The sum is: {result}")

        elif operation == "Subtract":
            result = num1 - num2
            st.success(f"The difference is: {result}")

        elif operation == "Multiply":
            result = num1 * num2
            st.success(f"The product is: {result}")

        elif operation == "Divide":
            if num2 != 0:
                result = num1 / num2
                st.success(f"The quotient is: {result}")
            else:
                st.error("Error: Division by zero is not allowed.")
    except Exception as e:
        error_trace = traceback.format_exc()
        st.error("An unexpected error occurred:{error_trace}")
