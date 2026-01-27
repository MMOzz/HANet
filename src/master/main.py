from core.system_info import get_system_info
from db.database import init_db
from core.scheduler import start_scheduler

print ("HANet Master starting...")

init_db()
print ("Database initialized")
start_scheduler(interval_seconds=10)

info = get_system_info()
print("System info:")
for key, value in info.items():
    print(f"  {key}: {value}")
    
