import streamlit as st
from services.profile_service import (
    get_profile,
    save_profile,
    update_profile
)

from utils import (
    calculate_bmi,
    calculate_bmr,
    calculate_calories
)
from utils import back_button
from components import (
    page_header,
    section_heading,
    kpi_row,
    profile_hero,
    entry_line,
    panel,
)

# ------------------------------
# PROFILE PAGE
# ------------------------------

def profile_page():

    user_id = st.session_state.user_id

    profile = get_profile(user_id) or {}

    profile.setdefault("name", st.session_state.user_name)
    profile.setdefault("age", 18)
    profile.setdefault("gender", "Male")
    profile.setdefault("height", 170)
    profile.setdefault("weight", 70)
    profile.setdefault("activity", "Moderate")
    profile.setdefault("goal", "Muscle Gain")

    page_header(
        "Profile",
        "Complete your fitness profile",
    )

    back_button("profile")

    # ---------------- HERO ----------------

    profile_hero(profile["name"], "FORGE 4.0 Member")

    # ---------------- PERSONAL ----------------

    section_heading("Personal Information", "user")

    c1, c2 = st.columns(2)

    with c1:

        name = st.text_input(
            "Full Name",
            value=profile["name"]
        )

        age = st.number_input(
            "Age",
            min_value=10,
            max_value=100,
            value=int(profile["age"])
        )

        gender = st.selectbox(
            "Gender",
            ["Male", "Female"],
            index=0 if profile["gender"] == "Male" else 1
        )

    with c2:

        height = st.number_input(
            "Height (cm)",
            min_value=100,
            max_value=250,
            value=int(profile["height"])
        )

        weight = st.number_input(
            "Weight (kg)",
            min_value=20,
            max_value=300,
            value=int(profile["weight"])
        )

        activity = st.selectbox(
            "Activity Level",
            [
                "Sedentary",
                "Light",
                "Moderate",
                "Active",
                "Athlete"
            ],
            index=[
                "Sedentary",
                "Light",
                "Moderate",
                "Active",
                "Athlete"
            ].index(profile["activity"])
        )

    goal = st.selectbox(

        "Fitness Goal",

        [
            "Muscle Gain",
            "Weight Loss",
            "Maintenance",
            "Strength",
            "Body Recomposition"
        ],

        index=[
            "Muscle Gain",
            "Weight Loss",
            "Maintenance",
            "Strength",
            "Body Recomposition"
        ].index(profile["goal"])

    )

    st.write("")

    # ---------------- CALCULATIONS ----------------

    bmi = calculate_bmi(weight, height)

    bmr = calculate_bmr(
        age,
        gender,
        weight,
        height
    )

    calories = calculate_calories(
        bmr,
        activity
    )

    section_heading("Health Metrics", "chart")

    kpi_row([
        ("target", "BMI", bmi),
        ("flame", "BMR", bmr),
        ("chart", "Calories", calories),
    ])

    st.write("")

    # ---------------- BMI STATUS ----------------

    if bmi < 18.5:
        bmi_status = "Underweight"

    elif bmi < 25:
        bmi_status = "Normal"

    elif bmi < 30:
        bmi_status = "Overweight"

    else:
        bmi_status = "Obese"

    section_heading("Health Summary", "target")

    with panel():

        entry_line("BMI Status", bmi_status)
        entry_line("Daily Calories", f"{calories} kcal")

        st.caption(
            "Keep updating your profile to receive better workout and "
            "diet recommendations."
        )


    st.write("")

    # ---------------- SAVE ----------------

    if st.button(
        "Save Profile",
        icon=":material/save:",
        use_container_width=True,
        type="primary",
    ):

        if name.strip() == "":

            st.error("Name cannot be empty.")

        else:

            data = {

                "name": name,

                "age": int(age),

                "gender": gender,

                "height": int(height),

                "weight": int(weight),

                "activity": activity,

                "goal": goal

            }

            if get_profile(user_id):

                update_profile(
                    user_id,
                    data
                )

            else:

                save_profile(
                    user_id,
                    data
                )

            st.session_state.user_name = name

            st.success(
                "Profile updated successfully."
            )

    st.write("")

    # ---------------- FITNESS TIPS ----------------

    tips = {

        "Muscle Gain":
        "Eat in a calorie surplus, consume enough protein, and follow progressive overload in training.",

        "Weight Loss":
        "Stay in a calorie deficit, prioritize protein, and include cardio with strength training.",

        "Maintenance":
        "Maintain balanced nutrition and stay consistent with workouts.",

        "Strength":
        "Focus on compound lifts, progressive overload, and proper recovery.",

        "Body Recomposition":
        "Eat sufficient protein, lift consistently, and monitor body measurements over time."

    }

    section_heading("Today's Recommendation", "target")

    st.info(
        tips.get(goal)
    )

    st.write("")

    # ---------------- FOOTER ----------------

    st.markdown(
        """
        <div class="forge-footer">
            FORGE 4.0<br>
            Build • Train • Transform
        </div>
        """,
        unsafe_allow_html=True
    )
