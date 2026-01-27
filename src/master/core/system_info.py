import os
import socket
import shutil
import time
import platform
import subprocess
from datetime import timedelta

def get_uptime_seconds():
    boot_time = time.time() - float(open("/proc/uptime").read().split()[0])
    return time.time() - boot_time

def get_cpu_temperature():
    try:
        temp = subprocess.check_output(
            ["vcgencmd", "measure_temp"]
        ).decode()
        return temp.replace("temp=", "").strip()
    except Exception:
        return "N/A"
    
def get_memory_info():
    meminfo = {}
    with open("/proc/meminfo", "r") as f:
        for line in f:
            key, value = line.split(":")
            meminfo[key.strip()] = int(value.strip().split()[0])  # in KB

    total = meminfo.get("MemTotal", 0) // 1024  # in MB
    available = meminfo.get("MemAvailable", 0) // 1024
    used = total - available
    percent = round((used / total) * 100, 1)

    return {
        "memory_total_mb": round(total, 1),
        "memory_used_mb": round(used, 1),
        "memory_percent": percent
    }

def get_disk_info():
    usage = shutil.disk_usage("/")
    total = usage.total / (1024 ** 3)  # in GB
    used = usage.used / (1024 ** 3)
    percent = round((used / total) * 100, 1)

    return {
        "disk_total_gb": round(total, 1),
        "disk_used_gb": round(used, 1),
        "disk_percent": percent
    }

def get_system_info():
    uptime_seconds = get_uptime_seconds()
    info={
        "hostname": socket.gethostname(),
        "os": os.uname().sysname,
        "uptime_seconds":  int(uptime_seconds),
        "uptime": f"{int(uptime_seconds) // 86400:02d} "
          f"{(int(uptime_seconds) % 86400) // 3600:02d}:"
          f"{(int(uptime_seconds) % 3600) // 60:02d}:"
          f"{int(uptime_seconds) % 60:02d}",
        "cpu_temperature": get_cpu_temperature(),
        "platform": platform.platform(),
    }

    info.update(get_memory_info())
    info.update(get_disk_info())

    return info