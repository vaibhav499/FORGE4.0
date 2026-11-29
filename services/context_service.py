from services.profile_service import get_profile
from services.workout_service import get_workout_history
from services.weight_service import weight_stats
from services.diet_service import diet_stats


def get_ai_context(user_id):
    """
    Collects important FORGE data for the AI Coach.

    Only a compact summary is returned so we don't
    send unnecessary data to Gemini.
    """

    context = {
        "profile": {},
        "workout": {},
        "weight": {},
        "diet": {}
    }

    # ---------------- PROFILE ----------------

    try:
        profile = get_profile(user_id)

        if profile:
            context["profile"] = {
                "name": profile.get("name"),
                "age": profile.get("age"),
                "height": profile.get("height"),
                "fitness_level": profile.get("fitness_level"),
                "goal": profile.get("goal"),
                "target_weight": profile.get("target_weight")
            }

    except Exception:
        context["profile"] = {}


    # ---------------- WORKOUT ----------------

    try:
        workouts = get_workout_history(user_id)

        context["workout"] = {
            "total_sessions": len(workouts),
            "recent_workouts": workouts[:5]
        }

    except Exception:
        context["workout"] = {}


    # ---------------- WEIGHT ----------------

    try:
        context["weight"] = weight_stats(user_id)

    except Exception:
        context["weight"] = {}


    # ---------------- DIET ----------------

    try:
        context["diet"] = diet_stats(user_id)

    except Exception:
        context["diet"] = {}


    return context