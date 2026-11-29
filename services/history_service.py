from services.workout_service import get_workout_history
from services.diet_service import get_diet_history
from services.weight_service import get_weight_history


# ---------------------------------------
# Get Complete Fitness History
# ---------------------------------------

def get_fitness_history(user_id):
    """
    Returns combined workout, diet and
    weight history for the logged-in user.
    """

    workouts = get_workout_history(user_id)
    diets = get_diet_history(user_id)
    weights = get_weight_history(user_id)

    history = []

    # -----------------------------------
    # Workout History
    # -----------------------------------

    for workout in workouts:

        history.append({
            "type": "Workout",
            "icon": "🏋️",
            "data": workout
        })

    # -----------------------------------
    # Diet History
    # -----------------------------------

    for diet in diets:

        history.append({
            "type": "Diet",
            "icon": "🍽",
            "data": diet
        })

    # -----------------------------------
    # Weight History
    # -----------------------------------

    for weight in weights:

        history.append({
            "type": "Weight",
            "icon": "⚖",
            "data": weight
        })

    return history


# ---------------------------------------
# History Summary
# ---------------------------------------

def history_summary(user_id):
    """
    Returns the total number of entries
    for each fitness category.
    """

    workouts = get_workout_history(user_id)
    diets = get_diet_history(user_id)
    weights = get_weight_history(user_id)

    return {
        "workouts": len(workouts),
        "diets": len(diets),
        "weights": len(weights),
        "total": (
            len(workouts)
            + len(diets)
            + len(weights)
        )
    }