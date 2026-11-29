import streamlit as st

from services.analytics_service import get_analytics
from services.weight_service import get_weight_history
from utils import back_button
from components import (
    page_header,
    section_heading,
    kpi_row,
    bar_chart,
    empty_state,
    loading,
)

# ---------------------------------------
# Analytics Page
# ---------------------------------------

def analytics_page():

    # ---------------------------------------
    # Page Header
    # ---------------------------------------

    page_header(
        "Analytics",
        "Track your fitness journey and monitor your progress",
    )

    back_button("analytics")

    # ---------------------------------------
    # Check Login
    # ---------------------------------------

    user_id = st.session_state.get("user_id")

    if not user_id:

        st.warning(
            "Please login first to access your analytics."
        )

        return

    # ---------------------------------------
    # Get Analytics
    # ---------------------------------------

    with loading("Loading analytics..."):
        analytics = get_analytics(
            user_id
        )

    workout = analytics.get(
        "workout",
        {}
    )

    diet = analytics.get(
        "diet",
        {}
    )

    weight = analytics.get(
        "weight",
        {}
    )

    # ---------------------------------------
    # Workout Analytics
    # ---------------------------------------

    section_heading("Workout Analytics", "dumbbell")

    kpi_row([
        ("calendar", "Workout sessions", workout.get("sessions", 0)),
        ("flame", "Calories burned", f"{workout.get('calories_burned', 0)} kcal"),
        ("clock", "Workout duration", f"{workout.get('duration', 0)} min"),
    ])

    st.write("")

    # ---------------------------------------
    # Diet Analytics
    # ---------------------------------------

    section_heading("Nutrition Analytics", "utensils")

    kpi_row([
        ("calendar", "Diet entries", diet.get("entries", 0)),
        ("flame", "Calories consumed", f"{diet.get('calories_consumed', 0)} kcal"),
        ("target", "Protein", f"{diet.get('protein', 0)} g"),
        ("chart", "Carbs", f"{diet.get('carbs', 0)} g"),
    ])

    st.write("")

    # ---------------------------------------
    # Weight Analytics
    # ---------------------------------------

    section_heading("Weight Analytics", "scale")

    current = weight.get("current")
    starting = weight.get("starting")
    change = weight.get("change", 0)

    change_display = f"+{change} kg" if change > 0 else f"{change} kg"

    kpi_row([
        ("scale", "Current weight", f"{current} kg" if current is not None else "--"),
        ("scale", "Starting weight", f"{starting} kg" if starting is not None else "--"),
        ("trend-up", "Weight change", change_display),
    ])

    st.write("")

    # ---------------------------------------
    # Weight Progress
    # (built from the same weight history data
    # that already powers the Weight page — no
    # new service, no invented metrics)
    # ---------------------------------------

    section_heading("Weight Progress", "trend-up")

    weight_history = get_weight_history(user_id)

    if len(weight_history) >= 2:

        chronological = list(reversed(weight_history))[-14:]

        values = [entry.get("weight", 0) for entry in chronological]

        labels = []
        for entry in chronological:
            created_at = entry.get("created_at")
            if created_at and hasattr(created_at, "strftime"):
                labels.append(created_at.strftime("%d %b"))
            else:
                labels.append("")

        bar_chart(values, labels, highlight_index=len(values) - 1)

    else:

        empty_state(
            "trend-up",
            "Not enough data yet",
            "Weight progress will appear here once you have "
            "recorded multiple weight entries.",
        )

    st.write("")
