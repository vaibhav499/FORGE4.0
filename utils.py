import hashlib
import streamlit as st


def back_button(page="dashboard"):
    if st.button("←", key=f"back_{page}"):
        st.session_state.page = "dashboard"
        st.rerun()

def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()


def calculate_bmi(weight, height):
    height = height / 100
    return round(weight / (height * height), 1)


def calculate_bmr(age, gender, weight, height):

    if gender == "Male":
        return int((10 * weight) + (6.25 * height) - (5 * age) + 5)

    return int((10 * weight) + (6.25 * height) - (5 * age) - 161)


def calculate_calories(bmr, activity):

    factors = {
        "Sedentary": 1.2,
        "Light": 1.375,
        "Moderate": 1.55,
        "Active": 1.725,
        "Athlete": 1.9
    }

    return int(bmr * factors.get(activity, 1.2))