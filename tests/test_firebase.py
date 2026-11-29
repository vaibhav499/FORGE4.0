from firebase_config import db

try:
    users = db.collection("users").stream()

    print("✅ Firebase Connected Successfully")

    count = 0
    for user in users:
        print(user.to_dict())
        count += 1

    print(f"\nTotal Users: {count}")

except Exception as e:
    print("❌ Firebase Error:")
    print(e)