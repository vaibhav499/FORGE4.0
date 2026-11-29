import streamlit as st

from services.settings_service import (
    get_settings,
    save_settings,
    update_settings,
    reset_settings
)
from utils import back_button
from components import page_header, section_heading, toast_success

# ---------------------------------------
# Settings Page
# ---------------------------------------

def settings_page():

    # -----------------------------------
    # Header
    # -----------------------------------

    page_header(
        "Settings",
        "Customize your FORGE 4.0 experience",
    )

    back_button("settings")

    # -----------------------------------
    # Login Check
    # -----------------------------------

    user_id = st.session_state.get("user_id")

    if not user_id:

        st.warning(
            "Please login first to access settings."
        )

        return

    # -----------------------------------
    # Load Settings
    # -----------------------------------

    settings = get_settings(user_id)

    # -----------------------------------
    # Account Section
    # -----------------------------------

    section_heading("Account", "user")

    account_col1, account_col2 = st.columns(2)

    with account_col1:

        st.text_input(
            "Name",
            value=st.session_state.get(
                "user_name",
                ""
            ),
            disabled=True
        )

    with account_col2:

        st.text_input(
            "User ID",
            value=user_id,
            disabled=True
        )

    st.write("")

    # -----------------------------------
    # Fitness Preferences
    # -----------------------------------

    section_heading("Preferences", "target")

    units = st.selectbox(
        "Measurement Units",
        [
            "Metric",
            "Imperial"
        ],
        index=(
            0
            if settings.get("units", "Metric") == "Metric"
            else 1
        )
    )

    st.write("")

    # -----------------------------------
    # Notifications
    # -----------------------------------

    section_heading("Notifications", "bell")

    notifications = st.toggle(
        "Enable Notifications",
        value=settings.get(
            "notifications",
            True
        )
    )

    workout_reminders = st.toggle(
        "Workout Reminders",
        value=settings.get(
            "workout_reminders",
            True
        )
    )

    diet_reminders = st.toggle(
        "Diet Reminders",
        value=settings.get(
            "diet_reminders",
            True
        )
    )

    st.write("")

    # -----------------------------------
    # AI Preferences
    # -----------------------------------

    section_heading("AI Preferences", "bot")

    ai_enabled = st.toggle(
        "Enable AI Features",
        value=settings.get(
            "ai_enabled",
            True
        )
    )

    st.caption(
        "Controls AI-powered features such as "
        "AI Diet and future AI Coach tools."
    )

    st.write("")

    # -----------------------------------
    # Save Settings
    # -----------------------------------

    if st.button(
        "Save Settings",
        icon=":material/save:",
        use_container_width=True,
        type="primary",
    ):

        new_settings = {
            "units": units,
            "notifications": notifications,
            "workout_reminders": workout_reminders,
            "diet_reminders": diet_reminders,
            "ai_enabled": ai_enabled
        }

        update_settings(
            user_id,
            new_settings
        )

        toast_success(
            "Settings saved successfully."
        )

        st.rerun()

    st.write("")

    # -----------------------------------
    # Danger Zone
    # -----------------------------------

    section_heading("Reset", "reset")

    st.warning(
        "Reset will restore all application "
        "settings to their default values."
    )

    if st.button(
        "Reset Settings",
        icon=":material/restart_alt:",
        use_container_width=True
    ):

        reset_settings(user_id)

        toast_success(
            "Settings restored to defaults."
        )

        st.rerun()

    st.write("")
