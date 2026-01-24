import os
try:
    import firebase_admin
    from firebase_admin import messaging, credentials
except Exception:
    firebase_admin = None

cred_path = os.environ.get("FIREBASE_CREDENTIALS")
if firebase_admin and cred_path and os.path.exists(cred_path):
    try:
        cred = credentials.Certificate(cred_path)
        firebase_admin.initialize_app(cred)
    except Exception:
        pass

def send_fcm_notification(token_or_topic, title, body):
    if not firebase_admin:
        print("FCM not configured")
        return None
    try:
        message = messaging.Message(notification=messaging.Notification(title=title, body=body), token=token_or_topic)
        res = messaging.send(message)
        return res
    except Exception as e:
        print("FCM send failed:", e)
        return None
