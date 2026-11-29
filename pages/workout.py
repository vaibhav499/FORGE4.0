import streamlit as st
import random

from services.workout_service import (
    save_workout,
    get_workout_history,
    delete_workout,
    workout_stats
)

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
    danger_button,
    toast_success,
    entry_body,
)


# ============================================================
# WORKOUT CATEGORIES
# ============================================================

WORKOUTS = {

    "Chest": [
        "Bench Press",
        "Incline Dumbbell Press",
        "Chest Fly",
        "Cable Fly",
        "Push Ups",
        "Chest Dips",
        "Pec Deck"
    ],

    "Back": [
        "Lat Pulldown",
        "Barbell Row",
        "Deadlift",
        "Seated Row",
        "Pull Ups",
        "T-Bar Row",
        "Single Arm Dumbbell Row"
    ],

    "Shoulders": [
        "Shoulder Press",
        "Lateral Raise",
        "Front Raise",
        "Rear Delt Fly",
        "Shrugs",
        "Arnold Press"
    ],

    "Legs": [
        "Squat",
        "Leg Press",
        "Romanian Deadlift",
        "Leg Extension",
        "Leg Curl",
        "Calf Raise",
        "Lunges",
        "Bulgarian Split Squat"
    ],

    "Arms": [
        "Barbell Curl",
        "Hammer Curl",
        "Preacher Curl",
        "Tricep Pushdown",
        "Skull Crusher",
        "Dips",
        "Overhead Tricep Extension"
    ],

    "Core": [
        "Crunch",
        "Leg Raise",
        "Russian Twist",
        "Plank",
        "Mountain Climber",
        "Hanging Leg Raise"
    ],

    "Full Body": [
        "Burpees",
        "Clean & Press",
        "Thrusters",
        "Kettlebell Swing",
        "Jump Squat",
        "Push Ups"
    ]
}


# ============================================================
# CALORIES
# ============================================================

def estimate_calories(duration):
    return int(duration * 7.5)


# ============================================================
# INITIALIZE SESSION STATE
# ============================================================

def initialize_workout_state():

    if "selected_exercises" not in st.session_state:
        st.session_state.selected_exercises = []

    if "custom_exercises" not in st.session_state:
        st.session_state.custom_exercises = []


# ============================================================
# ADD CUSTOM EXERCISE
# ============================================================

def add_custom_exercise():

    custom_name = st.session_state.get(
        "custom_exercise_input",
        ""
    ).strip()

    if not custom_name:
        st.warning("Please enter an exercise name.")
        return

    existing = (
        WORKOUTS.get(
            st.session_state.workout_category,
            []
        )
        + st.session_state.custom_exercises
    )

    if custom_name.lower() in [
        exercise.lower()
        for exercise in existing
    ]:
        st.warning("This exercise already exists.")
        return

    st.session_state.custom_exercises.append(
        custom_name
    )

    st.session_state.custom_exercise_input = ""

    st.success(
        f"{custom_name} added successfully."
    )


# ============================================================
# REMOVE EXERCISE
# ============================================================

def remove_exercise(exercise):

    if exercise in st.session_state.selected_exercises:

        st.session_state.selected_exercises.remove(
            exercise
        )


# ============================================================
# WORKOUT PAGE
# ============================================================

def workout_page():

    initialize_workout_state()

    # --------------------------------------------------------
    # HEADER
    # --------------------------------------------------------

    page_header(
        "Workout",
        "Build and record your complete workout session",
    )

    back_button("workout")

    user_id = st.session_state.user_id

    st.write("")


    # ========================================================
    # CATEGORY
    # ========================================================

    section_heading("Workout Category", "dumbbell")

    category = st.selectbox(
        "Choose your workout category",
        list(WORKOUTS.keys()),
        key="workout_category"
    )

    st.write("")


    # ========================================================
    # AVAILABLE EXERCISES
    # ========================================================

    section_heading("Select Exercises", "dumbbell")

    available_exercises = (
        WORKOUTS[category]
        + st.session_state.custom_exercises
    )

    selected = st.multiselect(
        "Select all exercises you performed",
        available_exercises,
        default=[
            exercise
            for exercise in st.session_state.selected_exercises
            if exercise in available_exercises
        ],
        key="exercise_selector"
    )

    st.session_state.selected_exercises = selected


    # ========================================================
    # SELECTED COUNT
    # ========================================================

    selected_count = len(
        st.session_state.selected_exercises
    )

    if selected_count > 0:

        st.caption(
            f"{selected_count} exercise"
            f"{'s' if selected_count != 1 else ''} selected"
        )

    else:

        st.caption(
            "Select the exercises you performed in this workout."
        )

    st.write("")

    # ---------------------------------------
    # ADD CUSTOM EXERCISE
    # ---------------------------------------

    section_heading("Add Custom Exercise", "plus")

    custom_exercise = st.text_input(
       "Exercise Name",
       placeholder="Example: Chest Press",
       key="custom_exercise_input",
       label_visibility="collapsed",
    )

    if st.button(
        "Add Exercise",
        icon=":material/add:",
        use_container_width=True
    ):

        custom_exercise = custom_exercise.strip()

        if not custom_exercise:

            st.warning("Please enter an exercise name.")

        elif custom_exercise in st.session_state.selected_exercises:

            st.warning("This exercise is already selected.")

        else:

            st.session_state.selected_exercises.append(
               custom_exercise
        )

        toast_success(
            f"{custom_exercise} added successfully."
        )

        st.rerun()

    st.write("")


    # ========================================================
    # EXERCISE CONFIGURATION
    # ========================================================

    exercise_details = []

    if selected_count > 0:

        section_heading("Exercise Details", "dumbbell")

        for index, exercise in enumerate(
            st.session_state.selected_exercises
        ):

            with entry_card():

                st.markdown(
                    f'<div class="forge-entry-title">{index + 1}. {exercise}</div>',
                    unsafe_allow_html=True,
                )

                with entry_body():

                    c1, c2, c3, c4 = st.columns(4)

                    with c1:

                        sets = st.number_input(
                            "Sets",
                            min_value=1,
                            max_value=20,
                            value=4,
                            step=1,
                            key=f"sets_{index}_{exercise}"
                        )

                    with c2:

                        reps = st.number_input(
                            "Reps",
                            min_value=1,
                            max_value=100,
                            value=10,
                            step=1,
                            key=f"reps_{index}_{exercise}"
                        )

                    with c3:

                        weight = st.number_input(
                            "Weight (kg)",
                            min_value=0.0,
                            max_value=500.0,
                            value=0.0,
                            step=0.5,
                            key=f"weight_{index}_{exercise}"
                        )

                    with c4:

                        st.write("")
                        if danger_button(
                            "Remove",
                            key=f"remove_{index}_{exercise}",
                            material_icon=":material/close:",
                        ):

                            remove_exercise(exercise)

                            st.rerun()


            exercise_details.append(
                {
                    "name": exercise,
                    "sets": sets,
                    "reps": reps,
                    "weight": weight
                }
            )

        st.write("")


    # ========================================================
    # DURATION
    # ========================================================

    section_heading("Workout Duration", "clock")

    duration = st.slider(
        "Workout Duration (Minutes)",
        min_value=10,
        max_value=180,
        value=60,
        step=5
    )


    # ========================================================
    # CALORIES
    # ========================================================

    calories = estimate_calories(
        duration
    )


    # ========================================================
    # WORKOUT SUMMARY
    # ========================================================

    st.write("")
    section_heading("Workout Summary", "chart")

    kpi_row([
        ("dumbbell", "Exercises", selected_count),
        ("clock", "Duration", f"{duration} min"),
        ("flame", "Estimated calories", f"{calories} kcal"),
    ])


    # ========================================================
    # NOTES
    # ========================================================

    st.write("")

    notes = st.text_area(
        "Workout Notes",
        placeholder="Example: Great chest pump today..."
    )


    st.write("")


    # ========================================================
    # SAVE WORKOUT
    # ========================================================

    if st.button(
        "Save Workout",
        icon=":material/save:",
        use_container_width=True,
        type="primary",
    ):

        if selected_count == 0:

            st.error(
                "Please select at least one exercise."
            )

        else:

            data = {

                "category": category,

                "exercises": exercise_details,

                "exercise_count": selected_count,

                "duration": duration,

                "calories": calories,

                "notes": notes,

                "status": "Completed"
            }

            save_workout(
                user_id,
                data
            )

            toast_success(
                "Workout session saved successfully."
            )

            # Clear current workout

            st.session_state.selected_exercises = []

            st.rerun()


    st.write("")


    # ========================================================
    # WORKOUT STATISTICS
    # ========================================================

    stats = workout_stats(
        user_id
    )

    section_heading("Workout Statistics", "chart")

    kpi_row([
        ("calendar", "Sessions", stats["sessions"]),
        ("clock", "Minutes", stats["duration"]),
        ("flame", "Calories", stats["calories"]),
    ])


    st.write("")


    # ========================================================
    # WORKOUT HISTORY
    # ========================================================

    section_heading("Workout History", "calendar")

    history = get_workout_history(
        user_id
    )


    if not history:

        empty_state(
            "dumbbell",
            "No workout history yet",
            "Save your first session to see it here.",
        )

    else:

        for workout in history:

            with entry_card():

                category_name = workout.get(
                    "category",
                    "-"
                )

                deleted = entry_card_header(
                    "dumbbell",
                    category_name,
                    f"{workout.get('duration', 0)} min &nbsp;•&nbsp; {workout.get('calories', 0)} kcal",
                    delete_key=f"delete_{workout['id']}",
                )

                with entry_body():

                    # ------------------------------------------------
                    # NEW MULTI-EXERCISE FORMAT
                    # ------------------------------------------------

                    exercises = workout.get(
                        "exercises"
                    )


                    if exercises:

                        entry_line("Exercises", str(len(exercises)))

                        for exercise in exercises:

                            name = exercise.get(
                                "name",
                                "Exercise"
                            )

                            sets_value = exercise.get(
                                "sets",
                                0
                            )

                            reps_value = exercise.get(
                                "reps",
                                0
                            )

                            weight_value = exercise.get(
                                "weight",
                                0
                            )

                            entry_line(
                                name,
                                f"{sets_value} sets × {reps_value} reps × {weight_value} kg",
                            )


                    # ------------------------------------------------
                    # OLD FORMAT COMPATIBILITY
                    # ------------------------------------------------

                    else:

                        exercise_name = workout.get(
                            "exercise",
                            "Exercise"
                        )

                        entry_line("Exercise", exercise_name)
                        entry_line("Sets", str(workout.get('sets', 0)))
                        entry_line("Reps", str(workout.get('reps', 0)))


                    # ------------------------------------------------
                    # NOTES
                    # ------------------------------------------------

                    if workout.get(
                        "notes"
                    ):

                        entry_notes(workout["notes"])


                if deleted:

                    delete_workout(
                        user_id,
                        workout["id"]
                    )

                    toast_success(
                        "Workout deleted."
                    )

                    st.rerun()


    st.write("")


    # ========================================================
    # MOTIVATION
    # ========================================================

    section_heading("Daily Motivation", "flame")

    quotes = [

        "Push yourself because no one else is going to do it for you.",

        "Discipline beats motivation.",

        "Every workout counts.",

        "Your only competition is yesterday's version of yourself.",

        "Consistency creates champions."

    ]

    st.success(
        random.choice(quotes)
    )

    st.write("")
