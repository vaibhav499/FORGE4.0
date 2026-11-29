import streamlit as st
from datetime import datetime, date, timedelta, timezone
from zoneinfo import ZoneInfo

from services.profile_service import get_profile
from services.workout_service import get_workout_history
from services.weight_service import latest_weight

from components import (
    page_header,
    section_heading,
    kpi_row,
    activity_row,
    empty_state,
    loading,
    panel,
)


# ============================================================
# GREETING
# ============================================================

def greeting():
    hour = datetime.now().hour

    if hour < 12:
        return "Good morning"
    elif hour < 17:
        return "Good afternoon"

    return "Good evening"


# ============================================================
# TODAY'S STATS
# (unchanged logic — only the rendering below has been redesigned)
# ============================================================

def get_today_stats(user_id):

    calories = 0
    workouts = 0
    current_weight = None
    goal = "--"

    # --------------------------------------------------------
    # WORKOUT
    # --------------------------------------------------------

    try:
        history = get_workout_history(user_id)

        today = date.today()

        for workout in history:

            created_at = workout.get("created_at")

            if not created_at:
                continue

            try:

                if hasattr(created_at, "date"):
                    workout_date = created_at.date()
                else:
                    workout_date = None

            except Exception:
                workout_date = None

            if workout_date == today:

                workouts += 1

                workout_calories = workout.get("calories", 0)

                try:
                    calories += float(workout_calories)
                except (TypeError, ValueError):
                    pass

    except Exception as e:
        print("Dashboard workout error:", e)


    # --------------------------------------------------------
    # WEIGHT
    # --------------------------------------------------------

    try:
        current_weight = latest_weight(user_id)

    except Exception as e:
        print("Dashboard weight error:", e)


    # --------------------------------------------------------
    # PROFILE / GOAL
    # --------------------------------------------------------

    try:
        profile = get_profile(user_id)

        if profile:
            goal = profile.get("goal", "--")

    except Exception as e:
        print("Dashboard profile error:", e)


    # Remove .0 from calories when it's a whole number
    if isinstance(calories, float) and calories.is_integer():
        calories = int(calories)


    return {
        "calories": calories,
        "workouts": workouts,
        "weight": current_weight,
        "goal": goal
    }


# ============================================================
# RECENT ACTIVITY
# (unchanged logic — only the rendering below has been redesigned)
# ============================================================

def get_recent_activity(user_id, limit=3):

    try:

        history = get_workout_history(user_id)

        if not history:
            return []

        # Make a copy so we don't modify original service data
        history = list(history)

        # ----------------------------------------------------
        # Sort newest first
        # ----------------------------------------------------

        def get_timestamp(workout):

            created_at = workout.get("created_at")

            if not created_at:
                return datetime.min

            try:

                if hasattr(created_at, "replace"):
                    return created_at.replace(tzinfo=None)

            except Exception:
                pass

            return datetime.min


        history.sort(
            key=get_timestamp,
            reverse=True
        )

        return history[:limit]

    except Exception as e:

        print("Recent activity error:", e)

        return []


# ============================================================
# WEEKLY PROGRESS (new — dashboard-layer aggregation only,
# built from the same get_workout_history() data already used
# above. No service-layer changes.)
# ============================================================

def get_weekly_progress(user_id):

    days = [date.today() - timedelta(days=offset) for offset in range(6, -1, -1)]
    counts = {d: 0 for d in days}

    try:
        history = get_workout_history(user_id)

        for workout in history:

            created_at = workout.get("created_at")

            if not created_at or not hasattr(created_at, "date"):
                continue

            try:
                workout_date = created_at.date()
            except Exception:
                continue

            if workout_date in counts:
                counts[workout_date] += 1

    except Exception as e:
        print("Dashboard weekly progress error:", e)

    return [(d, counts[d]) for d in days]


def _format_activity_date(created_at):
    """Same India-timezone formatting the app already used for recent activity."""

    activity_date = "Date unavailable"
    activity_time = ""

    if not created_at:
        return activity_date, activity_time

    try:

        # Firebase timestamp is stored in UTC
        if created_at.tzinfo is None:
            created_at = created_at.replace(tzinfo=timezone.utc)

        # Convert UTC → India Standard Time
        india_time = created_at.astimezone(ZoneInfo("Asia/Kolkata"))

        # Get today's date in India
        india_today = datetime.now(ZoneInfo("Asia/Kolkata")).date()

        workout_date = india_time.date()

        if workout_date == india_today:
            activity_date = "Today"

        elif workout_date == (india_today - timedelta(days=1)):
            activity_date = "Yesterday"

        else:
            activity_date = india_time.strftime("%d %b %Y")

        activity_time = india_time.strftime("%I:%M %p")

    except Exception as e:
        print("Recent activity date error:", e)
        activity_date = "Date unavailable"
        activity_time = ""

    return activity_date, activity_time


# ============================================================
# DASHBOARD
# ============================================================

def dashboard():

    # --------------------------------------------------------
    # USER
    # --------------------------------------------------------

    user_id = st.session_state.get("user_id")

    if not user_id:
        st.error("User session not found.")
        return

    # --------------------------------------------------------
    # DATA
    # --------------------------------------------------------

    with loading("Loading dashboard..."):
        stats = get_today_stats(user_id)
        recent_activity = get_recent_activity(user_id)
        weekly_progress = get_weekly_progress(user_id)

    # ========================================================
    # HEADER
    # ========================================================

    user_name = st.session_state.get("user_name", "")
    page_header(
        f"{greeting()}, {user_name.split(' ')[0] if user_name else 'there'}",
        "Here's where your training stands today.",
    )

    # ========================================================
    # KPI ROW
    # ========================================================

    weight_display = f"{stats['weight']} kg" if stats["weight"] is not None else "--"

    kpi_row([
        ("flame", "Calories today", stats["calories"]),
        ("dumbbell", "Workouts today", stats["workouts"]),
        ("scale", "Current weight", weight_display),
        ("target", "Goal", stats["goal"] or "--"),
    ])

    st.write("")

    # ========================================================
    # MAIN CONTENT — Today's Workout + Weekly Progress
    # ========================================================

    col_left, col_right = st.columns([1.15, 1])

    with col_left:
        with panel():
            section_heading("Today's Workout", "dumbbell")

            todays_workouts = [
                w for w in get_workout_history(user_id)
                if hasattr(w.get("created_at"), "date") and w["created_at"].date() == date.today()
            ]

            if todays_workouts:
                for workout in todays_workouts:
                    name = workout.get("name", workout.get("workout", "Workout"))
                    duration = workout.get("duration", 0)
                    cal = workout.get("calories", 0)
                    activity_row(
                        "dumbbell",
                        name,
                        f"{duration} min &nbsp;•&nbsp; {cal} kcal",
                    )
            else:
                empty_state(
                    "dumbbell",
                    "No workout logged yet today",
                    "Log a session to see it here.",
                )
                if st.button("Log Workout", key="dash_log_workout_cta", use_container_width=True, type="primary"):
                    st.session_state.page = "workout"
                    st.rerun()


    with col_right:
        with panel():
            section_heading("This Week", "chart")

            max_count = max([c for _, c in weekly_progress] + [1])
            bars_html = '<div class="forge-bars">'
            for d, count in weekly_progress:
                height_pct = int((count / max_count) * 100) if max_count else 0
                height_pct = max(height_pct, 6) if count > 0 else 6
                is_today = "is-active" if d == date.today() else ""
                bars_html += (
                    '<div class="forge-bar-col">'
                    f'<div class="forge-bar {is_today}" style="height:{height_pct}%;"></div>'
                    f'<div class="forge-bar-label">{d.strftime("%a")[0]}</div>'
                    '</div>'
                )
            bars_html += '</div>'
            st.markdown(bars_html, unsafe_allow_html=True)

            total_week = sum(c for _, c in weekly_progress)
            st.markdown(
                f'<p class="forge-caption">'
                f'{total_week} workout{"s" if total_week != 1 else ""} logged this week</p>',
                unsafe_allow_html=True,
            )

            if st.button("View Analytics", key="dash_view_analytics", use_container_width=True):
                st.session_state.page = "analytics"
                st.rerun()


    st.write("")

    # ========================================================
    # QUICK ACTIONS
    # ========================================================

    section_heading("Quick Actions", "bolt")

    qa1, qa2, qa3, qa4 = st.columns(4)

    with qa1:
        if st.button("Log Workout", key="qa_workout", icon=":material/fitness_center:", use_container_width=True):
            st.session_state.page = "workout"
            st.rerun()

    with qa2:
        if st.button("Log Meal", key="qa_diet", icon=":material/restaurant:", use_container_width=True):
            st.session_state.page = "diet"
            st.rerun()

    with qa3:
        if st.button("Log Weight", key="qa_weight", icon=":material/monitor_weight:", use_container_width=True):
            st.session_state.page = "weight"
            st.rerun()

    with qa4:
        if st.button("AI Coach", key="qa_coach", icon=":material/smart_toy:", use_container_width=True):
            st.session_state.page = "coach"
            st.rerun()


    st.write("")

    # ========================================================
    # RECENT ACTIVITY
    # ========================================================

    section_heading("Recent Activity", "calendar")

    with panel():

        if recent_activity:

            for workout in recent_activity:

                workout_name = workout.get("name", workout.get("workout", "Workout"))
                duration = workout.get("duration", 0)
                calories = workout.get("calories", 0)
                created_at = workout.get("created_at")

                activity_date, activity_time = _format_activity_date(created_at)

                if activity_time:
                    date_display = f"{activity_date} &nbsp;•&nbsp; {activity_time}"
                else:
                    date_display = activity_date

                activity_row(
                    "dumbbell",
                    workout_name,
                    f"{date_display} &nbsp;•&nbsp; {duration} min &nbsp;•&nbsp; {calories} kcal",
                )

        else:
            empty_state(
                "inbox",
                "No recent activity",
                "Your latest workouts will appear here.",
            )

