import streamlit as st

# Page setup
st.set_page_config(page_title="Dark Calculator", page_icon="🧮", layout="centered")

# Custom Dark CSS Styling
st.markdown("""
    <style>
        .stApp {
            background-color: #1e1e2f;
            color: #ffffff;
            padding: 2rem;
            border-radius: 10px;
        }

        h1 {
            text-align: center;
            color: #00ffcc;
            font-size: 40px;
        }

        label {
            font-size: 18px !important;
            color: #ffffff !important;
        }

        .stTextInput > div > input {
            background-color: #333344;
            color: #ffffff;
            font-size: 18px;
            height: 3em;
            border: 1px solid #555;
            border-radius: 8px;
        }

        .stSelectbox > div {
            background-color: #333344 !important;
            color: #ffffff !important;
        }

        .stButton > button {
            background-color: #00b894;
            color: white;
            font-size: 18px;
            padding: 0.6em 2em;
            border-radius: 8px;
            border: none;
        }

        .stButton > button:hover {
            background-color: #019875;
            transition: 0.3s;
        }

        .stMarkdown {
            color: #ffffff;
        }
    </style>
""", unsafe_allow_html=True)

# Title
st.title("🧮 Dark Mode Calculator")

# Input
col1, col2 = st.columns(2)

with col1:
    num1 = st.text_input("Enter First Number")

with col2:
    num2 = st.text_input("Enter Second Number")

# Operation
operation = st.selectbox("Choose Operation", ["➕ Add", "➖ Subtract", "✖️ Multiply", "➗ Divide"])

# Button and Logic
if st.button("Calculate"):
    try:
        n1 = float(num1)
        n2 = float(num2)

        if operation == "➕ Add":
            result = n1 + n2
        elif operation == "➖ Subtract":
            result = n1 - n2
        elif operation == "✖️ Multiply":
            result = n1 * n2
        elif operation == "➗ Divide":
            result = n1 / n2

        st.markdown(f"<h3 style='color:#00ffcc;'>✅ Result: {result}</h3>", unsafe_allow_html=True)
    except ZeroDivisionError:
        st.error("❌ Cannot divide by zero.")
    except:
        st.error("❌ Invalid input. Please enter valid numbers.")
