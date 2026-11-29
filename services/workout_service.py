from firebase_config import db
from firebase_admin import firestore


# -------------------------------
# Collection Name
# -------------------------------
COLLECTION = "workouts"


# -------------------------------
# Save Today's Workout
# -------------------------------
def save_workout(user_id, data):
    

    data.setdefault("status", "Completed")
    data["created_at"] = firestore.SERVER_TIMESTAMP

    db.collection(COLLECTION)\
        .document(user_id)\
        .collection("history")\
        .add(data)


# -------------------------------
# Get Workout History
# -------------------------------
def get_workout_history(user_id):

    docs = (
        db.collection(COLLECTION)
        .document(user_id)
        .collection("history")
        .order_by(
            "created_at",
            direction=firestore.Query.DESCENDING
        )       
        .stream()
    )
    workouts = []

    for doc in docs:
        item = doc.to_dict()
        item["id"] = doc.id
        workouts.append(item)

    return workouts


# -------------------------------
# Delete Workout
# -------------------------------
def delete_workout(user_id, workout_id):

    db.collection(COLLECTION)\
        .document(user_id)\
        .collection("history")\
        .document(workout_id)\
        .delete()


# -------------------------------
# Total Workouts
# -------------------------------
def total_workouts(user_id):

    history = get_workout_history(user_id)

    return len(history)


# -------------------------------
# Total Calories Burned
# -------------------------------
def total_calories(user_id):

    history = get_workout_history(user_id)

    total = 0

    for workout in history:
        total += workout.get("calories", 0)

    return total


# -------------------------------
# Latest Workout
# -------------------------------
def latest_workout(user_id):

    history = get_workout_history(user_id)

    if history:
        return history[0]

    return None


# -------------------------------
# Workout Statistics
# -------------------------------
def workout_stats(user_id):

    history = get_workout_history(user_id)

    total_sessions = len(history)

    total_duration = sum(
        workout.get("duration", 0)
        for workout in history
    )

    total_burn = sum(
        workout.get("calories", 0)
        for workout in history
    )

    return {
        "sessions": total_sessions,
        "duration": total_duration,
        "calories": total_burn
    }