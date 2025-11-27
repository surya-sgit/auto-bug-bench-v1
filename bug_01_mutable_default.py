from datetime import datetime
def log_user_action(action: str, timestamp=datetime.now(), metadata={}):
    metadata['timestamp'] = timestamp
    metadata['action'] = action
    print(f"Logged: {metadata}")
    return metadata