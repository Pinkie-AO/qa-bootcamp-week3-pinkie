# Test user 1: Has notifications enabled
pinkie = {
    "id": 1,
    "username": "pinkie",
    "settings": {
        "notifications": True
    }
}

# Test user 2: Has no settings
jane = {
    "id": 2,
    "username": "jane"
}

# Test user 3: Has settings but no notifications
alex = {
    "id": 3,
    "username": "alex",
    "settings": {}
}

def is_notified(user):
    settings = user.get("settings") or {}
    return settings.get("notifications", False)

print("pinkie", is_notified(pinkie))
print("jane", is_notified(jane))
print("alex", is_notified(alex))