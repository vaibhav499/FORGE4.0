import streamlit as st
from firebase_config import db
from utils import hash_password
from components import auth_brand, hide_sidebar, toast_success


# ---------------- LOGIN ----------------

def login_page():

    hide_sidebar()
    auth_brand("Train Smarter. Become Stronger.")

    with st.container(key="forge-auth-center"):
        col1, col2, col3 = st.columns([1, 1.3, 1])

    with col2:


        st.markdown(
            """
            <div class="forge-auth-heading">Welcome back</div>
            <div class="forge-auth-subheading">Log in to continue your training</div>
            """,
            unsafe_allow_html=True,
        )

        email = st.text_input("Email", key="login_email", placeholder="you@example.com")
        password = st.text_input(
            "Password",
            type="password",
            key="login_password",
            placeholder="••••••••",
        )

        if st.button("Log In", key="login_submit", use_container_width=True, type="primary"):

            if not email or not password:
                st.warning("Enter both your email and password.")

            else:
                users = db.collection("users").where(
                    "email",
                    "==",
                    email
                ).stream()

                found = False

                for user in users:

                    data = user.to_dict()

                    if data["password"] == hash_password(password):

                        found = True

                        st.session_state.logged_in = True
                        st.session_state.user_id = data["user_id"]
                        st.session_state.user_name = data["name"]
                        st.session_state.page = "dashboard"

                        st.rerun()

                if not found:
                    st.error("Invalid email or password.")

        st.markdown(
            '<div class="forge-auth-divider">or</div>',
            unsafe_allow_html=True,
        )

        if st.button(
            "Create New Account",
            key="login_to_signup",
            use_container_width=True,
        ):
            st.session_state.page = "signup"
            st.rerun()



# ---------------- SIGNUP ----------------

def signup_page():

    hide_sidebar()
    auth_brand("Create your account")

    with st.container(key="forge-auth-center-signup"):
        col1, col2, col3 = st.columns([1, 1.3, 1])

    with col2:


        st.markdown(
            """
            <div class="forge-auth-heading">Get started</div>
            <div class="forge-auth-subheading">Create your FORGE account</div>
            """,
            unsafe_allow_html=True,
        )

        name = st.text_input(
            "Name",
            key="signup_name",
            placeholder="Your full name",
        )

        email = st.text_input(
            "Email",
            key="signup_email",
            placeholder="you@example.com",
        )

        password = st.text_input(
            "Password",
            type="password",
            key="signup_password",
            placeholder="At least 6 characters",
        )

        if st.button(
            "Create Account",
            key="signup_submit",
            use_container_width=True,
            type="primary",
        ):

            if not name or not email or not password:
                st.warning("Fill in your name, email and password.")

            elif len(password) < 6:
                st.warning("Password should be at least 6 characters.")

            else:
                users = db.collection("users").where(
                    "email",
                    "==",
                    email
                ).stream()

                if list(users):

                    st.error("Email already exists.")

                else:

                    user_ref = db.collection("users").document()

                    user_ref.set({

                        "user_id": user_ref.id,
                        "name": name,
                        "email": email,
                        "password": hash_password(password)

                    })

                    toast_success("Account created successfully.")

                    st.session_state.page = "login"

                    st.rerun()

        st.markdown(
            '<div class="forge-auth-divider">or</div>',
            unsafe_allow_html=True,
        )

        if st.button(
            "Back to Login",
            key="signup_to_login",
            use_container_width=True,
        ):
            st.session_state.page = "login"
            st.rerun()

