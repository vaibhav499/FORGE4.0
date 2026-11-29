from firebase_config import db
from firebase_admin import firestore


# -------------------------------
# Collection Name
# -------------------------------
COLLECTION = "diets"


# -------------------------------
# Save Today's Diet
# -------------------------------
def save_diet(user_id, data):
    """
    Saves a new diet entry for the logged-in user.

    user_id : Logged-in user's Firebase user ID
    data    : Diet dictionary
    """

    data = data.copy()

    data.setdefault("status", "Completed")
    data["created_at"] = firestore.SERVER_TIMESTAMP

    (
        db.collection(COLLECTION)
        .document(user_id)
        .collection("history")
        .add(data)
    )


# -------------------------------
# Get Diet History
# -------------------------------
def get_diet_history(user_id):
    """
    Returns all saved diet entries
    from newest to oldest.
    """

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

    diets = []

    for doc in docs:

        item = doc.to_dict()

        item["id"] = doc.id

        diets.append(item)

    return diets


# -------------------------------
# Delete Diet Entry
# -------------------------------
def delete_diet(user_id, diet_id):
    """
    Deletes a specific diet entry.
    """

    (
        db.collection(COLLECTION)
        .document(user_id)
        .collection("history")
        .document(diet_id)
        .delete()
    )


# -------------------------------
# Total Diet Entries
# -------------------------------
def total_diet_entries(user_id):
    """
    Returns total number of saved diet entries.
    """

    history = get_diet_history(user_id)

    return len(history)


# -------------------------------
# Total Calories Consumed
# -------------------------------
def total_calories_consumed(user_id):
    """
    Calculates total calories
    from all saved diet entries.
    """

    history = get_diet_history(user_id)

    total = 0

    for diet in history:

        total += diet.get(
            "calories",
            0
        )

    return total


# -------------------------------
# Total Protein Consumed
# -------------------------------
def total_protein_consumed(user_id):
    """
    Calculates total protein
    from all saved diet entries.
    """

    history = get_diet_history(user_id)

    total = 0

    for diet in history:

        total += diet.get(
            "protein",
            0
        )

    return total


# -------------------------------
# Latest Diet
# -------------------------------
def latest_diet(user_id):
    """
    Returns the latest saved diet entry.
    """

    history = get_diet_history(user_id)

    if history:

        return history[0]

    return None


# -------------------------------
# Diet Statistics
# -------------------------------
def diet_stats(user_id):
    """
    Returns overall diet statistics.
    """

    history = get_diet_history(user_id)

    total_entries = len(history)

    total_calories = sum(
        diet.get(
            "calories",
            0
        )
        for diet in history
    )

    total_protein = sum(
        diet.get(
            "protein",
            0
        )
        for diet in history
    )

    total_carbs = sum(
        diet.get(
            "carbs",
            0
        )
        for diet in history
    )

    total_fat = sum(
        diet.get(
            "fat",
            0
        )
        for diet in history
    )

    return {

        "entries": total_entries,

        "calories": total_calories,

        "protein": total_protein,

        "carbs": total_carbs,

        "fat": total_fat

    }