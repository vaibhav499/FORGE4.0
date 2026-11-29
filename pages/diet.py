import streamlit as st

from services.diet_service import (
    save_diet,
    get_diet_history,
    delete_diet,
    diet_stats
)

from services.profile_service import get_profile
from utils import back_button
from components import (
    page_header,
    section_heading,
    kpi_row,
    entry_card,
    entry_card_header,
    entry_line,
    entry_notes,
    empty_state,
    toast_success,
    entry_body,
)

# ---------------------------------------
# Meal Data
# ---------------------------------------

MEALS = {
    "Breakfast": [
        "Oats",
        "Eggs",
        "Omelette",
        "Paneer Sandwich",
        "Poha",
        "Upma",
        "Protein Shake"
    ],

    "Lunch": [
        "Rice & Dal",
        "Roti & Sabzi",
        "Chicken & Rice",
        "Paneer & Roti",
        "Rajma Rice",
        "Chole Rice"
    ],

    "Snacks": [
        "Banana",
        "Apple",
        "Greek Yogurt",
        "Peanuts",
        "Almonds",
        "Protein Bar",
        "Protein Shake"
    ],

    "Dinner": [
        "Roti & Sabzi",
        "Paneer & Roti",
        "Chicken & Rice",
        "Dal & Rice",
        "Eggs & Roti",
        "Grilled Chicken"
    ]
}


# ---------------------------------------
# Nutrition Data
# ---------------------------------------

NUTRITION = {

    "Oats": {
        "calories": 300,
        "protein": 10,
        "carbs": 50,
        "fat": 8
    },

    "Eggs": {
        "calories": 155,
        "protein": 13,
        "carbs": 1,
        "fat": 11
    },

    "Omelette": {
        "calories": 250,
        "protein": 18,
        "carbs": 3,
        "fat": 18
    },

    "Paneer Sandwich": {
        "calories": 400,
        "protein": 20,
        "carbs": 40,
        "fat": 18
    },

    "Poha": {
        "calories": 250,
        "protein": 5,
        "carbs": 45,
        "fat": 6
    },

    "Upma": {
        "calories": 250,
        "protein": 6,
        "carbs": 40,
        "fat": 7
    },

    "Protein Shake": {
        "calories": 250,
        "protein": 30,
        "carbs": 15,
        "fat": 5
    },

    "Rice & Dal": {
        "calories": 450,
        "protein": 16,
        "carbs": 75,
        "fat": 8
    },

    "Roti & Sabzi": {
        "calories": 400,
        "protein": 12,
        "carbs": 60,
        "fat": 12
    },

    "Chicken & Rice": {
        "calories": 550,
        "protein": 40,
        "carbs": 65,
        "fat": 12
    },

    "Paneer & Roti": {
        "calories": 500,
        "protein": 25,
        "carbs": 50,
        "fat": 20
    },

    "Rajma Rice": {
        "calories": 500,
        "protein": 18,
        "carbs": 80,
        "fat": 10
    },

    "Chole Rice": {
        "calories": 500,
        "protein": 18,
        "carbs": 78,
        "fat": 11
    },

    "Banana": {
        "calories": 105,
        "protein": 1,
        "carbs": 27,
        "fat": 0
    },

    "Apple": {
        "calories": 95,
        "protein": 1,
        "carbs": 25,
        "fat": 0
    },

    "Greek Yogurt": {
        "calories": 150,
        "protein": 15,
        "carbs": 10,
        "fat": 5
    },

    "Peanuts": {
        "calories": 170,
        "protein": 7,
        "carbs": 6,
        "fat": 14
    },

    "Almonds": {
        "calories": 165,
        "protein": 6,
        "carbs": 6,
        "fat": 14
    },

    "Protein Bar": {
        "calories": 220,
        "protein": 20,
        "carbs": 22,
        "fat": 7
    },

    "Dal & Rice": {
        "calories": 450,
        "protein": 16,
        "carbs": 75,
        "fat": 8
    },

    "Eggs & Roti": {
        "calories": 450,
        "protein": 22,
        "carbs": 45,
        "fat": 18
    },

    "Grilled Chicken": {
        "calories": 350,
        "protein": 45,
        "carbs": 0,
        "fat": 15
    }
}


# ---------------------------------------
# Diet Page
# ---------------------------------------

def diet_page():

    page_header(
        "Nutrition",
        "Track your daily meals and stay on top of your macros",
    )

    back_button("diet")

    # ---------------------------------------
    # Check Login
    # ---------------------------------------

    user_id = st.session_state.get("user_id")

    if not user_id:

        st.warning(
            "Please login first to access your diet planner."
        )

        return

    # ---------------------------------------
    # Load Profile
    # ---------------------------------------

    profile = get_profile(user_id) or {}

    calorie_target = profile.get(
        "calories",
        2000
    )

    protein_target = round(
        profile.get("weight", 70) * 1.6
    )

    st.write("")

    # ---------------------------------------
    # Daily Nutrition Target
    # ---------------------------------------

    section_heading("Daily Nutrition Target", "target")

    kpi_row([
        ("flame", "Daily calories", f"{calorie_target} kcal"),
        ("target", "Protein target", f"{protein_target} g"),
    ])

    st.write("")

    # ---------------------------------------
    # Add Meal
    # ---------------------------------------

    section_heading("Add Meal", "utensils")

    col1, col2 = st.columns(2)

    with col1:

        meal = st.selectbox(
            "Meal Type",
            list(MEALS.keys())
        )

    with col2:

        food = st.selectbox(
            "Food",
            MEALS[meal]
        )

    nutrition = NUTRITION.get(
        food,
        {
            "calories": 0,
            "protein": 0,
            "carbs": 0,
            "fat": 0
        }
    )

    st.write("")

    st.caption("Nutrition information (per serving)")

    kpi_row([
        ("flame", "Calories", f"{nutrition['calories']} kcal"),
        ("target", "Protein", f"{nutrition['protein']} g"),
        ("chart", "Carbs", f"{nutrition['carbs']} g"),
        ("droplet", "Fat", f"{nutrition['fat']} g"),
    ])

    st.write("")

    quantity = st.number_input(
        "Quantity / Servings",
        min_value=1,
        max_value=10,
        value=1
    )

    notes = st.text_area(
        "Meal Notes",
        placeholder="Example: Added extra vegetables..."
    )

    # ---------------------------------------
    # Calculate Total Nutrition
    # ---------------------------------------

    total_calories = (
        nutrition["calories"] * quantity
    )

    total_protein = (
        nutrition["protein"] * quantity
    )

    total_carbs = (
        nutrition["carbs"] * quantity
    )

    total_fat = (
        nutrition["fat"] * quantity
    )

    st.write("")

    # ---------------------------------------
    # Save Meal
    # ---------------------------------------

    if st.button(
        "Save Meal",
        icon=":material/save:",
        use_container_width=True,
        type="primary",
    ):

        data = {

            "meal": meal,

            "food": food,

            "quantity": quantity,

            "calories": total_calories,

            "protein": total_protein,

            "carbs": total_carbs,

            "fat": total_fat,

            "notes": notes,

            "status": "Completed"

        }

        save_diet(
            user_id,
            data
        )

        toast_success(
            "Meal saved successfully."
        )

        st.rerun()

    st.write("")

    # ---------------------------------------
    # Nutrition Statistics
    # ---------------------------------------

    stats = diet_stats(user_id)

    section_heading("Nutrition Statistics", "chart")

    kpi_row([
        ("flame", "Calories", f"{stats['calories']} kcal"),
        ("target", "Protein", f"{stats['protein']} g"),
        ("chart", "Carbs", f"{stats['carbs']} g"),
        ("droplet", "Fat", f"{stats['fat']} g"),
    ])

    st.write("")

    # ---------------------------------------
    # Diet History
    # ---------------------------------------

    section_heading("Diet History", "calendar")

    history = get_diet_history(user_id)

    if not history:

        empty_state(
            "utensils",
            "No meals logged yet",
            "Log a meal to see it here.",
        )

    else:

        for diet in history:

            with entry_card():

                deleted = entry_card_header(
                    "utensils",
                    diet.get('food', 'Meal'),
                    f"{diet.get('meal', '-')} &nbsp;•&nbsp; {diet.get('quantity', 1)}x",
                    delete_key=f"delete_diet_{diet['id']}",
                )

                with entry_body():

                    entry_line("Calories", f"{diet.get('calories', 0)} kcal")
                    entry_line("Protein", f"{diet.get('protein', 0)} g")
                    entry_line("Carbs", f"{diet.get('carbs', 0)} g")
                    entry_line("Fat", f"{diet.get('fat', 0)} g")

                    if diet.get("notes"):
                        entry_notes(diet["notes"])


                if deleted:

                    delete_diet(
                        user_id,
                        diet["id"]
                    )

                    toast_success(
                        "Diet entry deleted."
                    )

                    st.rerun()

    st.write("")

    # ---------------------------------------
    # Water Tracker
    # ---------------------------------------

    section_heading("Water Intake", "droplet")

    water = st.slider(
        "Today's Water Intake (Litres)",
        min_value=0.0,
        max_value=10.0,
        value=2.0,
        step=0.5
    )

    water_goal = 3.0

    water_progress = min(
        water / water_goal,
        1.0
    )

    st.progress(
        water_progress
    )

    st.caption(
        f"{water}L / {water_goal}L"
    )

    st.write("")
