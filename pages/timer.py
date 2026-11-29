import streamlit as st
import time
from datetime import datetime
from utils import back_button
from components import page_header, section_heading, timer_display, status_badge

# ---------------------------------------
# Timer Helpers
# ---------------------------------------

def format_time(seconds):
    seconds = max(0, int(seconds))

    minutes = seconds // 60
    remaining_seconds = seconds % 60

    return f"{minutes:02d}:{remaining_seconds:02d}"

def format_stopwatch(seconds):
    seconds = max(0, int(seconds))

    hours = seconds // 3600
    minutes = (seconds % 3600) // 60
    remaining_seconds = seconds % 60

    return f"{hours:02d}:{minutes:02d}:{remaining_seconds:02d}"


# ---------------------------------------
# Session State
# ---------------------------------------

def initialize_timer_state():

    defaults = {
        "timer_mode": "Rest Timer",

        "countdown_seconds": 60,
        "countdown_remaining": 60,
        "countdown_running": False,
        "countdown_started_at": None,

        "stopwatch_elapsed": 0,
        "stopwatch_running": False,
        "stopwatch_started_at": None,

        "selected_preset": 60,
    }

    for key, value in defaults.items():

        if key not in st.session_state:
            st.session_state[key] = value


# ---------------------------------------
# Rest Timer
# ---------------------------------------

def rest_timer():

    # -----------------------------------
    # Presets
    # -----------------------------------

    section_heading("Quick Presets", "clock")

    p1, p2, p3, p4 = st.columns(4)

    presets = [
        (p1, 30),
        (p2, 60),
        (p3, 90),
        (p4, 120),
    ]

    for column, seconds in presets:

        with column:

            is_active = st.session_state.selected_preset == seconds

            if st.button(
                f"{seconds}s",
                use_container_width=True,
                key=f"preset_{seconds}",
                type="primary" if is_active else "secondary",
            ):

                st.session_state.selected_preset = seconds
                st.session_state.countdown_seconds = seconds
                st.session_state.countdown_remaining = seconds
                st.session_state.countdown_running = False
                st.session_state.countdown_started_at = None

                st.rerun()

    st.write("")

    # -----------------------------------
    # Custom Timer
    # -----------------------------------

    section_heading("Custom Timer", "clock")

    c1, c2 = st.columns(2)

    with c1:

        custom_minutes = st.number_input(
            "Minutes",
            min_value=0,
            max_value=59,
            value=1,
            step=1,
            key="custom_minutes"
        )

    with c2:

        custom_seconds = st.number_input(
            "Seconds",
            min_value=0,
            max_value=59,
            value=0,
            step=1,
            key="custom_seconds"
        )

    custom_total = (
        int(custom_minutes) * 60
        + int(custom_seconds)
    )

    if st.button(
        "Set Custom Timer",
        icon=":material/tune:",
        use_container_width=True
    ):

        if custom_total <= 0:

            st.warning(
                "Please enter a time greater than 0 seconds."
            )

        else:

            st.session_state.countdown_seconds = custom_total
            st.session_state.countdown_remaining = custom_total
            st.session_state.countdown_running = False
            st.session_state.countdown_started_at = None

            st.rerun()

    st.write("")

    # -----------------------------------
    # Countdown Display
    # -----------------------------------

    remaining = st.session_state.countdown_remaining
    total = st.session_state.countdown_seconds or 1
    running = st.session_state.countdown_running

    timer_display(
        "Rest Time",
        format_time(remaining),
        is_running=running,
    )

    status_badge("Running" if running else ("Ready" if remaining == total else "Paused"))

    progress = min(max((total - remaining) / total, 0.0), 1.0)
    st.progress(progress)

    st.write("")

    # -----------------------------------
    # Countdown Controls
    # -----------------------------------

    b1, b2, b3 = st.columns(3)

    with b1:

        if not st.session_state.countdown_running:

            if st.button(
                "Start",
                icon=":material/play_arrow:",
                use_container_width=True,
                key="countdown_start",
                type="primary",
            ):

                if st.session_state.countdown_remaining <= 0:

                    st.session_state.countdown_remaining = (
                        st.session_state.countdown_seconds
                    )

                st.session_state.countdown_running = True
                st.session_state.countdown_started_at = time.time()

                st.rerun()

        else:

            if st.button(
                "Pause",
                icon=":material/pause:",
                use_container_width=True,
                key="countdown_pause",
                type="primary",
            ):

                elapsed = (
                    time.time()
                    - st.session_state.countdown_started_at
                )

                st.session_state.countdown_remaining = max(
                    0,
                    st.session_state.countdown_remaining
                    - int(elapsed)
                )

                st.session_state.countdown_running = False
                st.session_state.countdown_started_at = None

                st.rerun()

    with b2:

        if st.button(
            "Reset",
            icon=":material/restart_alt:",
            use_container_width=True,
            key="countdown_reset"
        ):

            st.session_state.countdown_remaining = (
                st.session_state.countdown_seconds
            )

            st.session_state.countdown_running = False
            st.session_state.countdown_started_at = None

            st.rerun()

    with b3:

        if st.button(
            "+10 sec",
            icon=":material/add:",
            use_container_width=True,
            key="countdown_add"
        ):

            st.session_state.countdown_remaining += 10

            if st.session_state.countdown_remaining > 0:
                st.session_state.countdown_running = False
                st.session_state.countdown_started_at = None

            st.rerun()

    # -----------------------------------
    # Countdown Running Logic
    # -----------------------------------

    if st.session_state.countdown_running:

        elapsed = (
            time.time()
            - st.session_state.countdown_started_at
        )

        current_remaining = max(
            0,
            st.session_state.countdown_remaining
            - int(elapsed)
        )

        if current_remaining <= 0:

            st.session_state.countdown_remaining = 0
            st.session_state.countdown_running = False
            st.session_state.countdown_started_at = None

            st.success(
                "Rest complete. Time to train."
            )

        else:

            st.session_state.countdown_remaining = current_remaining

            time.sleep(0.2)
            st.rerun()

    st.write("")


# ---------------------------------------
# Stopwatch
# ---------------------------------------

def stopwatch():

    elapsed = st.session_state.stopwatch_elapsed

    if st.session_state.stopwatch_running:

        elapsed += int(
            time.time()
            - st.session_state.stopwatch_started_at
        )

    timer_display(
        "Workout Time",
        format_stopwatch(elapsed),
        is_running=st.session_state.stopwatch_running,
    )

    status_badge("Running" if st.session_state.stopwatch_running else "Stopped")

    st.write("")

    s1, s2, s3 = st.columns(3)

    with s1:

        if not st.session_state.stopwatch_running:

            if st.button(
                "Start",
                icon=":material/play_arrow:",
                use_container_width=True,
                key="stopwatch_start",
                type="primary",
            ):

                st.session_state.stopwatch_running = True
                st.session_state.stopwatch_started_at = time.time()

                st.rerun()

        else:

            if st.button(
                "Pause",
                icon=":material/pause:",
                use_container_width=True,
                key="stopwatch_pause",
                type="primary",
            ):

                st.session_state.stopwatch_elapsed = elapsed
                st.session_state.stopwatch_running = False
                st.session_state.stopwatch_started_at = None

                st.rerun()

    with s2:

        if st.button(
            "Reset",
            icon=":material/restart_alt:",
            use_container_width=True,
            key="stopwatch_reset"
        ):

            st.session_state.stopwatch_elapsed = 0
            st.session_state.stopwatch_running = False
            st.session_state.stopwatch_started_at = None

            st.rerun()

    with s3:

        st.metric(
            "Minutes",
            f"{elapsed // 60}"
        )

    if st.session_state.stopwatch_running:

        time.sleep(0.2)
        st.rerun()


# ---------------------------------------
# Current Clock
# ---------------------------------------

def current_clock():

    now = datetime.now()

    current_time = now.strftime("%I:%M:%S %p")
    current_date = now.strftime("%A, %d %B %Y")

    timer_display(
        "Local Time",
        current_time,
        sub=current_date,
    )


# ---------------------------------------
# Timer Page
# ---------------------------------------

def timer_page():

    initialize_timer_state()

    # -----------------------------------
    # Header
    # -----------------------------------

    page_header(
        "Timer",
        "Rest, train and track your workout time",
    )

    back_button("timer")

    # -----------------------------------
    # Timer Navigation
    # -----------------------------------

    mode = st.radio(
        "Timer Mode",
        [
            "Rest Timer",
            "Stopwatch",
            "Clock"
        ],
        horizontal=True,
        key="timer_mode"
    )

    st.write("")

    # -----------------------------------
    # Selected Mode
    # -----------------------------------

    if mode == "Rest Timer":

        rest_timer()

    elif mode == "Stopwatch":

        stopwatch()

    elif mode == "Clock":

        current_clock()

    st.write("")
