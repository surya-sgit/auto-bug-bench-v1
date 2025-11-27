from datetime import datetime, timedelta
import pytz
def is_expired(db_date):
    current_time = datetime.now() 
    # BUG: Comparing naive (local) vs aware (UTC)
    if current_time > db_date: return True
    return False