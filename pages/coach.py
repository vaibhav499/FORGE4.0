import streamlit as st

from services.ai_service import generate_response
from services.context_service import get_ai_context
from utils import back_button
from components import page_header, icon


SUGGESTED_PROMPTS = [
    "Suggest a workout for today",
    "What should I eat today?",
    "How is my progress?",
]


def _submit(prompt_text: str):
    """
    Shared submit path for both the chat input and the suggested-
    prompt buttons, so there is exactly one place that talks to
    generate_response()/get_ai_context() — unchanged from before.
    """

    st.session_state.coach_messages.append(
        {
            "role": "user",
            "content": prompt_text
        }
    )

    user_id = st.session_state.user_id

    with st.spinner("FORGE AI Coach is thinking..."):

        context = get_ai_context(user_id)

        response = generate_response(
            prompt_text,
            context
        )

    st.session_state.coach_messages.append(
        {
            "role": "assistant",
            "content": response
        }
    )


def coach_page():

    page_header(
        "AI Coach",
        "Your personal AI fitness coach, powered by FORGE data",
    )

    back_button("coach")

    # ---------------- CHAT HISTORY ----------------

    if "coach_messages" not in st.session_state:
        st.session_state.coach_messages = []

    # ---------------- WELCOME / EMPTY STATE ----------------

    if not st.session_state.coach_messages:

        st.markdown(
            f"""
            <div class="forge-chat-intro">
                <div class="forge-chat-intro-header">
                    <div class="forge-mark">{icon("bot", size=16, color="#14161A")}</div>
                    <div class="forge-chat-intro-title">FORGE AI Coach</div>
                </div>
                <p class="forge-chat-intro-sub">
                    Ask about workouts, nutrition, weight goals or your
                    recorded progress — answers are personalized to your
                    FORGE data.
                </p>
            </div>
            """,
            unsafe_allow_html=True,
        )

        cols = st.columns(len(SUGGESTED_PROMPTS))

        for col, suggestion in zip(cols, SUGGESTED_PROMPTS):

            with col:

                if st.button(
                    suggestion,
                    key=f"suggested_{suggestion}",
                    use_container_width=True,
                ):

                    _submit(suggestion)

                    st.rerun()

        st.write("")

    # ---------------- DISPLAY CHAT ----------------

    for message in st.session_state.coach_messages:

        is_error = (
            message["role"] == "assistant"
            and message["content"].startswith("AI Error:")
        )

        avatar = ":material/smart_toy:" if message["role"] == "assistant" else None

        with st.chat_message(message["role"], avatar=avatar):

            if is_error:
                st.markdown(
                    f'<div class="forge-chat-error">{message["content"]}</div>',
                    unsafe_allow_html=True,
                )
            else:
                st.markdown(message["content"])

    # ---------------- USER INPUT ----------------

    prompt = st.chat_input(
        "Ask your AI Coach anything..."
    )

    if prompt:

        with st.chat_message("user"):
            st.markdown(prompt)

        with st.chat_message("assistant", avatar=":material/smart_toy:"):

            with st.spinner("FORGE AI Coach is thinking..."):

                user_id = st.session_state.user_id

                context = get_ai_context(user_id)

                response = generate_response(
                    prompt,
                    context
                )

            is_error = response.startswith("AI Error:")

            if is_error:
                st.markdown(
                    f'<div class="forge-chat-error">{response}</div>',
                    unsafe_allow_html=True,
                )
            else:
                st.markdown(response)

        # Save conversation turn

        st.session_state.coach_messages.append(
            {
                "role": "user",
                "content": prompt
            }
        )

        st.session_state.coach_messages.append(
            {
                "role": "assistant",
                "content": response
            }
        )
