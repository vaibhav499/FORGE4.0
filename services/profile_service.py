from firebase_config import db


def get_profile(user_id):
    doc = db.collection("profiles").document(user_id).get()

    if doc.exists:
        return doc.to_dict()

    return None


def save_profile(user_id, data):
    db.collection("profiles").document(user_id).set(data)


def update_profile(user_id, data):
    db.collection("profiles").document(user_id).update(data)