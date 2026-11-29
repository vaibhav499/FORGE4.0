import streamlit as st
from styles import load_css
from components import render_sidebar, reset_container_keys
from pages.profile import profile_page
from pages.workout import workout_page
from pages.diet import diet_page
from pages.weight import weight_page
from pages.analytics import analytics_page
from pages.history import history_page
from pages.timer import timer_page
from pages.settings import settings_page
from pages.coach import coach_page

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="FORGE 4.0",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------------- LOAD CSS ----------------
load_css()
reset_container_keys()  # per-run counter for keyed card/panel containers

# ---------------- SESSION ----------------
if "page" not in st.session_state:
    st.session_state.page = "login"
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if "user_id" not in st.session_state:
    st.session_state.user_id = None

if "user_name" not in st.session_state:
    st.session_state.user_name = ""
# ---------------- IMPORT PAGES ----------------
from auth import login_page, signup_page
from dashboard import dashboard

# ---------------- APPLICATION SHELL ----------------
# The persistent sidebar is rendered once, here, for every logged-in
# page. auth.py hides the sidebar itself on the login/signup screens
# (hide_sidebar()), since there is no navigation to show before login.
if st.session_state.logged_in and st.session_state.page not in ("login", "signup"):
    render_sidebar(active_page=st.session_state.page)

# ---------------- NAVIGATION ----------------
if st.session_state.page == "login":
    login_page()

elif st.session_state.page == "signup":
    signup_page()

elif st.session_state.page == "dashboard":
    dashboard()
elif st.session_state.page == "profile":
    profile_page()
elif st.session_state.page == "workout":
    workout_page()
elif st.session_state.page == "diet":
    diet_page()
elif st.session_state.page == "weight":
    weight_page()    
elif st.session_state.page == "analytics":
    analytics_page()
elif st.session_state.page == "history":
    history_page()
elif st.session_state.page == "timer":
    timer_page()
elif st.session_state.page == "settings":
    settings_page()
elif st.session_state.page == "coach":
    coach_page()