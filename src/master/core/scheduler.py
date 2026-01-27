import time
from core.system_info import get_system_info
from db.database import log_value

def start_scheduler(interval_seconds=10):
    print(f"Scheduler started (interval = {interval_seconds}s)")

    while True:
        info = get_system_info()
        for key, value in info.items():
            log_value(key, str(value))
            print(f"Logged {key}: {value}")

        time.sleep(interval_seconds)  