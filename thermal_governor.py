import psutil
import os
import time
import subprocess

# --- CONFIGURATION ---
TEMP_THRESHOLD = 75  # The 'Danger Zone' temperature in Celsius
CHECK_INTERVAL = 5   # How often to check (seconds)

def set_low_power_mode():
    """Forces the laptop into Power Saver mode to reduce heat."""
    print("[!] HEAT ALERT: Switching to Power Saver Mode...")
    # This command uses the Windows 'powercfg' to set the Power Saver plan
    subprocess.run(["powercfg", "/setactive", "a1841308-3541-4fab-bc81-f71556f20b4a"], shell=True)

def set_balanced_mode():
    """Returns the laptop to normal performance once it cools down."""
    print("[*] COOL: Returning to Balanced Mode...")
    subprocess.run(["powercfg", "/setactive", "381b4222-f694-41f0-9685-ff5bb260df2e"], shell=True)

def kill_high_cpu_tasks():
    """Finds 'Rogue' apps using more than 20% CPU and pauses them."""
    for proc in psutil.process_iter(['pid', 'name', 'cpu_percent']):
        try:
            if proc.info['cpu_percent'] > 20.0:
                print(f"[!] Throttling high-usage process: {proc.info['name']}")
                # In a real scenario, we could lower priority instead of killing
                proc.nice(psutil.BELOW_NORMAL_PRIORITY_CLASS)
        except (psutil.NoSuchProcess, psutil.AccessDenied):
            pass

print("--- SMART THERMAL GOVERNOR ACTIVE ---")

try:
    while True:
        # 1. Get Temperature (Note: sensors_temperatures might not work on all Windows HW)
        # We use CPU load as a proxy for heat if sensors are locked.
        cpu_load = psutil.cpu_percent(interval=1)
        
        print(f"Current System Load: {cpu_load}%")

        if cpu_load > 80:
            set_low_power_mode()
            kill_high_cpu_tasks()
        elif cpu_load < 40:
            set_balanced_mode()

        time.sleep(CHECK_INTERVAL)

except KeyboardInterrupt:
    print("Governor stopped.")