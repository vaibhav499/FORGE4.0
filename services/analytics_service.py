from services.workout_service import workout_stats
from services.diet_service import diet_stats
from services.weight_service import weight_stats


# ---------------------------------------
# Get Complete Analytics
# ---------------------------------------

def get_analytics(user_id):
    """
    Returns combined fitness analytics
    for the logged-in user.
    """

    workout = workout_stats(user_id)

    diet = diet_stats(user_id)

    weight = weight_stats(user_id)

    return {
        "workout": {
            "sessions": workout.get(
                "sessions",
                0
            ),
            "duration": workout.get(
                "duration",
                0
            ),
            "calories_burned": workout.get(
                "calories",
                0
            )
        },

        "diet": {
            "entries": diet.get(
                "entries",
                0
            ),
            "calories_consumed": diet.get(
                "calories",
                0
            ),
            "protein": diet.get(
                "protein",
                0
            ),
            "carbs": diet.get(
                "carbs",
                0
            ),
            "fat": diet.get(
                "fat",
                0
            )
        },

        "weight": {
            "current": weight.get(
                "current"
            ),
            "starting": weight.get(
                "starting"
            ),
            "change": weight.get(
                "change",
                0
            ),
            "entries": weight.get(
                "entries",
                0
            )
        }
    }