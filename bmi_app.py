import streamlit as st

# --- Set page config ---
st.set_page_config(page_title="Mei's BMI Calculator", page_icon="💖", layout="centered")

# --- Add custom CSS ---
st.markdown(
    """
    <style>
    .stApp {
        background-color: #d5a6bd;  
    }
    </style>
    """,
    unsafe_allow_html=True
)

# --- App title ---
st.title("💖 Mei's BMI Calculator 💖")
st.write("Specially for Xiao Ana's use")
st.write("Enter your height and weight below!")


# --- Functions ---
def calc_bmi(weight, height):
    return weight / (height ** 2)

def conv_jin(weight):
    return weight * 2

def conv_lbs(weight):
    return weight * 2.20462

def bmi_category(bmi):
    if bmi < 18.5:
        return "Underweight"
    elif 18.5 <= bmi < 23:
        return "Normal "
    else:
        return "Overweight"

# --- User Inputs ---
height = st.number_input("Height (meters)", min_value=0.0, step=0.01, format="%.2f")
weight = st.number_input("Weight (kg)", min_value=0.0, step=0.1, format="%.1f")

if st.button("Calculate"):
    if height <= 0 or weight <= 0:
        st.error("Height and weight must be greater than 0!")
    else:
        bmi = calc_bmi(weight, height)
        st.subheader(f"Your BMI: {bmi:.2f}")
        st.write(f"Category: **{bmi_category(bmi)}**")

        jin = conv_jin(weight)
        lbs = conv_lbs(weight)
        st.subheader("Other Measurements:")
        st.write(f"• Chinese Jin: **{jin:.2f} jin** 🏮")
        st.write(f"• Pounds: **{lbs:.2f} lbs** 🐮")
