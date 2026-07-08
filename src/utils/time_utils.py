from datetime import datetime, timedelta

def get_window_start(window_hours: int) -> datetime:
    return datetime.now() - timedelta(hours=window_hours)

def get_timestamp_str() -> str:
    return datetime.now().isoformat()
