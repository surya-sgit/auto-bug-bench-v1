def validate_session(session_id):
    ADMIN_ID = 1000
    # BUG: using 'is' for integer comparison
    if session_id is ADMIN_ID:
        return "Granted"
    return "Denied"