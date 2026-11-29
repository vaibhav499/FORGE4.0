import streamlit as st

from services.weight_service import (
    save_weight,
    get_weight_history,
    delete_weight,
    weight_stats
)
from utils import back_button
from components import (
    page_header,
    section_heading,
    kpi_row,
    entry_card,
    entry_card_header,
    empty_state,
    format_datetime_label,
    bar_chart,
    toast_success,
)

# ---------------------------------------
# Weight Page
# ---------------------------------------

def weight_page():

    # ---------------------------------------
    # Page Header
    # ---------------------------------------

    page_header(
        "Weight",
        "Track your weight and monitor your progress",
    )

    back_button("weight")

    # ---------------------------------------
    # Check Login
    # ---------------------------------------

    user_id = st.session_state.get("user_id")

    if not user_id:

        st.warning(
            "Please login first to access your weight tracker."
        )

        return

    # ---------------------------------------
    # Get Statistics
    # ---------------------------------------

    stats = weight_stats(user_id)

    current_weight = stats.get(
        "current"
    )

    starting_weight = stats.get(
        "starting"
    )

    weight_difference = stats.get(
        "change",
        0
    )

    total_entries = stats.get(
        "entries",
        0
    )

    # ---------------------------------------
    # Weight Overview
    # ---------------------------------------

    section_heading("Weight Overview", "scale")

    change_display = (
        f"+{weight_difference} kg" if weight_difference > 0
        else f"{weight_difference} kg"
    )

    kpi_row([
        ("scale", "Current weight", f"{current_weight} kg" if current_weight is not None else "--"),
        ("target", "Starting weight", f"{starting_weight} kg" if starting_weight is not None else "--"),
        ("trend-up", "Weight change", change_display),
        ("calendar", "Total entries", total_entries),
    ])

    st.write("")

    # ---------------------------------------
    # Weight Trend (built from the same weight
    # history data already used below — no new
    # service calls, no invented data)
    # ---------------------------------------

    history_for_trend = get_weight_history(user_id)

    if len(history_for_trend) >= 2:

        section_heading("Weight Trend", "trend-up")

        chronological = list(reversed(history_for_trend))[-10:]

        values = [entry.get("weight", 0) for entry in chronological]

        labels = []
        for entry in chronological:
            created_at = entry.get("created_at")
            if created_at and hasattr(created_at, "strftime"):
                labels.append(created_at.strftime("%d %b"))
            else:
                labels.append("")

        bar_chart(values, labels, highlight_index=len(values) - 1)

        st.write("")

    # ---------------------------------------
    # Add New Weight
    # ---------------------------------------

    section_heading("Record Your Weight", "plus")

    weight = st.number_input(
        "Enter your current weight (kg)",
        min_value=20.0,
        max_value=300.0,
        value=70.0,
        step=0.1
    )

    if st.button(
        "Save Weight",
        icon=":material/save:",
        use_container_width=True,
        type="primary",
    ):

        save_weight(
            user_id,
            weight
        )

        toast_success(
            "Weight saved successfully."
        )

        st.rerun()

    st.write("")

    # ---------------------------------------
    # Weight History
    # ---------------------------------------

    section_heading("Weight History", "calendar")

    history = get_weight_history(
        user_id
    )

    if not history:

        empty_state(
            "scale",
            "No weight records yet",
            "Add your first weight entry above.",
        )

    else:

        for entry in history:

            weight_value = entry.get(
                "weight",
                0
            )

            created_at = entry.get(
                "created_at"
            )

            with entry_card():

                deleted = entry_card_header(
                    "scale",
                    f"{weight_value} kg",
                    format_datetime_label(created_at),
                    delete_key=f"delete_weight_{entry['id']}",
                )

                if deleted:

                    delete_weight(
                        user_id,
                        entry["id"]
                    )

                    toast_success(
                        "Weight entry deleted."
                    )

                    st.rerun()

    st.write("")

    # ---------------------------------------
    # Progress Message
    # ---------------------------------------

    if current_weight is not None:

        if weight_difference < 0:

            st.success(
                f"Great progress! You have lost "
                f"{abs(weight_difference)} kg "
                f"since your first recorded weight."
            )

        elif weight_difference > 0:

            st.info(
                f"You have gained "
                f"{weight_difference} kg "
                f"since your first recorded weight."
            )

        else:

            st.info(
                "Your weight is currently "
                "the same as your starting weight."
            )

    st.write("")
