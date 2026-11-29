from firebase_config import db
from firebase_admin import firestore


# ---------------------------------------
# Collection Name
# ---------------------------------------

COLLECTION = "weights"


# ---------------------------------------
# Save Weight
# ---------------------------------------

def save_weight(user_id, weight):
    """
    Saves a new weight entry for the logged-in user.

    user_id : Logged-in user's Firebase user ID
    weight  : Weight in kilograms
    """

    data = {
        "weight": float(weight),
        "created_at": firestore.SERVER_TIMESTAMP
    }

    (
        db.collection(COLLECTION)
        .document(user_id)
        .collection("history")
        .add(data)
    )


# ---------------------------------------
# Get Weight History
# ---------------------------------------

def get_weight_history(user_id):
    """
    Returns all weight entries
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

    history = []

    for doc in docs:

        item = doc.to_dict()

        item["id"] = doc.id

        history.append(item)

    return history


# ---------------------------------------
# Delete Weight Entry
# ---------------------------------------

def delete_weight(user_id, weight_id):
    """
    Deletes a specific weight entry.
    """

    (
        db.collection(COLLECTION)
        .document(user_id)
        .collection("history")
        .document(weight_id)
        .delete()
    )


# ---------------------------------------
# Latest Weight
# ---------------------------------------

def latest_weight(user_id):
    """
    Returns the latest recorded weight.
    """

    history = get_weight_history(user_id)

    if history:

        return history[0].get(
            "weight",
            0
        )

    return None


# ---------------------------------------
# Starting Weight
# ---------------------------------------

def starting_weight(user_id):
    """
    Returns the oldest recorded weight.
    """

    history = get_weight_history(user_id)

    if history:

        return history[-1].get(
            "weight",
            0
        )

    return None


# ---------------------------------------
# Weight Change
# ---------------------------------------

def weight_change(user_id):
    """
    Calculates the difference between
    starting weight and current weight.

    Positive value  = Weight gained
    Negative value  = Weight lost
    """

    current = latest_weight(user_id)

    starting = starting_weight(user_id)

    if current is None or starting is None:

        return 0

    return round(
        current - starting,
        1
    )


# ---------------------------------------
# Weight Statistics
# ---------------------------------------

def weight_stats(user_id):
    """
    Returns complete weight statistics.
    """

    history = get_weight_history(user_id)

    if not history:

        return {
            "current": None,
            "starting": None,
            "change": 0,
            "entries": 0
        }

    current = history[0].get(
        "weight",
        0
    )

    starting = history[-1].get(
        "weight",
        0
    )

    change = round(
        current - starting,
        1
    )

    return {

        "current": current,

        "starting": starting,

        "change": change,

        "entries": len(history)

    }