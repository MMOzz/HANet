from core.system_info import get_system_info

print ("HANet Master starting...")

info = get_system_info()
print("System info:")
for key, value in info.items():
    print(f"  {key}: {value}")
    
