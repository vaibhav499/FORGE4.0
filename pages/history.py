from datetime import datetime, timezone

import streamlit as st

from services.history_service import (
    get_fitness_history,
    history_summary
)
from utils import back_button
from components import (
    page_header,
    section_heading,
    kpi_row,
    entry_card,
    entry_card_header,
    format_timestamp,
    empty_state,
)

# ---------------------------------------
# Type -> icon / display mapping
# (presentation-only — the service already
# returns "type": "Workout"/"Diet"/"Weight")
# ---------------------------------------

TYPE_ICON = {
    "Workout": "dumbbell",
    "Diet": "utensils",
    "Weight": "scale",
}


def _sort_key(item):
    """Sort combined history newest-first using the same created_at
    field each record already carries. Presentation-only — the
    service still returns the same records, just re-ordered here."""

    created_at = item.get("data", {}).get("created_at")

    if created_at and hasattr(created_at, "timestamp"):
        try:
            if created_at.tzinfo is None:
                created_at = created_at.replace(tzinfo=timezone.utc)
            return created_at.timestamp()
        except Exception:
            return 0

    return 0


def history_page():

    # ---------------------------------------
    # Page Header
    # ---------------------------------------

    page_header(
        "History",
        "Your complete fitness activity timeline",
    )

    back_button("history")

    # ---------------------------------------
    # Login Check
    # ---------------------------------------

    user_id = st.session_state.get("user_id")

    if not user_id:

        st.warning(
            "Please login first to access your history."
        )

        return

    # ---------------------------------------
    # Summary
    # ---------------------------------------

    summary = history_summary(user_id)

    section_heading("Activity Summary", "chart")

    kpi_row([
        ("dumbbell", "Workouts", summary.get("workouts", 0)),
        ("utensils", "Diet entries", summary.get("diets", 0)),
        ("scale", "Weight entries", summary.get("weights", 0)),
        ("calendar", "Total activities", summary.get("total", 0)),
    ])

    st.write("")

    # ---------------------------------------
    # Filters
    # ---------------------------------------

    section_heading("Activity History", "filter")

    filter_type = st.selectbox(
        "Filter Activity",
        [
            "All",
            "Workout",
            "Diet",
            "Weight"
        ]
    )

    # ---------------------------------------
    # Get History
    # ---------------------------------------

    history = get_fitness_history(user_id)

    # ---------------------------------------
    # Sort newest-first across all types
    # (the service concatenates by type; we
    # only reorder for display)
    # ---------------------------------------

    history = sorted(history, key=_sort_key, reverse=True)

    # ---------------------------------------
    # Apply Filter
    # ---------------------------------------

    if filter_type != "All":

        history = [
            item
            for item in history
            if item.get("type") == filter_type
        ]

    # ---------------------------------------
    # Display History
    # ---------------------------------------

    if not history:

        empty_state(
            "inbox",
            "No activity found",
            "Try a different filter or log some activity.",
        )

    else:

        last_group_label = None

        for item in history:

            activity_type = item.get(
                "type",
                "Activity"
            )

            data = item.get(
                "data",
                {}
            )

            created_at = data.get("created_at")
            date_label, time_label = "", ""
            if created_at:
                date_label, time_label = format_timestamp(created_at)

            # ------------------------------------------------
            # Date group heading (Today / Yesterday / date)
            # ------------------------------------------------

            group_label = date_label or "Earlier"

            if group_label != last_group_label:

                st.markdown(
                    f'<div class="forge-date-group-label">{group_label}</div>',
                    unsafe_allow_html=True,
                )

                last_group_label = group_label

            icon_name = TYPE_ICON.get(activity_type, "inbox")

            # ------------------------------------------------
            # Build a compact subtitle per activity type
            # ------------------------------------------------

            if activity_type == "Workout":

                title = data.get("workout", data.get("category", "Workout"))
                subtitle = (
                    f"{data.get('duration', 0)} min &nbsp;•&nbsp; "
                    f"{data.get('calories', 0)} kcal"
                )

            elif activity_type == "Diet":

                title = data.get("food", "Meal")
                subtitle = (
                    f"{data.get('meal', '-')} &nbsp;•&nbsp; "
                    f"{data.get('calories', 0)} kcal &nbsp;•&nbsp; "
                    f"{data.get('protein', 0)} g protein"
                )

            elif activity_type == "Weight":

                title = f"{data.get('weight', 0)} kg"
                subtitle = "Weight recorded"

            else:

                title = activity_type
                subtitle = ""

            if time_label:
                subtitle = f"{subtitle} &nbsp;•&nbsp; {time_label}" if subtitle else time_label

            with entry_card():

                entry_card_header(icon_name, title, subtitle)

    st.write("")
