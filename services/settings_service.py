from firebase_config import db


# ---------------------------------------
# Collection Name
# ---------------------------------------

COLLECTION = "settings"


# ---------------------------------------
# Default Settings
# ---------------------------------------

DEFAULT_SETTINGS = {
    "units": "Metric",
    "notifications": True,
    "workout_reminders": True,
    "diet_reminders": True,
    "ai_enabled": True,
}


# ---------------------------------------
# Get Settings
# ---------------------------------------

def get_settings(user_id):
    """
    Returns the user's application settings.

    If settings do not exist, default settings
    are returned.
    """

    doc = (
        db.collection(COLLECTION)
        .document(user_id)
        .get()
    )

    if doc.exists:
        settings = doc.to_dict()

        for key, value in DEFAULT_SETTINGS.items():

            if key not in settings:
                settings[key] = value

        return settings

    return DEFAULT_SETTINGS.copy()


# ---------------------------------------
# Save Settings
# ---------------------------------------

def save_settings(user_id, data):
    """
    Creates or completely replaces the user's settings.
    """

    settings = DEFAULT_SETTINGS.copy()
    settings.update(data)

    (
        db.collection(COLLECTION)
        .document(user_id)
        .set(settings)
    )


# ---------------------------------------
# Update Settings
# ---------------------------------------

def update_settings(user_id, data):
    """
    Updates only the supplied settings.
    """

    (
        db.collection(COLLECTION)
        .document(user_id)
        .set(
            data,
            merge=True
        )
    )


# ---------------------------------------
# Reset Settings
# ---------------------------------------

def reset_settings(user_id):
    """
    Resets the user's settings to defaults.
    """

    (
        db.collection(COLLECTION)
        .document(user_id)
        .set(
            DEFAULT_SETTINGS.copy()
        )
    )


# ---------------------------------------
# Get Single Setting
# ---------------------------------------

def get_setting(user_id, key):
    """
    Returns a single setting value.
    """

    settings = get_settings(user_id)

    return settings.get(
        key,
        DEFAULT_SETTINGS.get(key)
    )


# ---------------------------------------
# Update Single Setting
# ---------------------------------------

def update_setting(user_id, key, value):
    """
    Updates one individual setting.
    """

    update_settings(
        user_id,
        {
            key: value
        }
    )