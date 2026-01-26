import time
import socket
import platform
import os

class HANetMaster:
    def __init__(self):
        self.start_time = time.time()
        self.hostname = socket.gethostname()

    def get_uptime(self):
        return(time.time() - self.start_time)
    
    def get_system_info(self):
        return {
            "hostname": self.hostname,
            "platform": platform.system(),
            "platform_release": platform.release(),
            "phyton_version": platform.python_version(),
            "pid": os.getpid(),
            "uptime_seconds": self.get_uptime(),
        }
    
    def run(self):
        print("HANet Master starting...")
        info = self.get_system_info()

        for key, value in info.items():
            print(f"{key}: {value}")

        print("HANet Master running (pres Crtl+C to stop)")
        while True:
            time.sleep(5)