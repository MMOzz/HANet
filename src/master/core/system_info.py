import os
import time
import platform
import subprocess
from datetime import timedelta

def get_system_info():
    # uptime_seconds = time.time() - os.stat('/proc/1').st_ctime
    boot_time = time.time() - float(open("/proc/uptime").read().split()[0])
    uptime_seconds = time.time() - boot_time

    try:
        temp = subprocess.check_output(
            ["vcgencmd", "measure_temp"]
        ).decode()
        cpu_temp = temp.replace("temp=", "").strip()
        
    except Exception:
        cpu_temp = "N/A"

    return {
        "hostname": platform.node(),
        "os": platform.system(),
        "uptime_seconds":  int(uptime_seconds),
        "uptime": f"{int(uptime_seconds) // 86400:02d} "
          f"{(int(uptime_seconds) % 86400) // 3600:02d}:"
          f"{(int(uptime_seconds) % 3600) // 60:02d}:"
          f"{int(uptime_seconds) % 60:02d}",
        "cpu_temperature": cpu_temp
    }