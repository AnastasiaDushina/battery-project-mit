from simulation_class import Battery
from datetime import datetime
import pandas as pd
import os

# Get the absolute path to the data file (clean version)
base_dir = os.path.dirname(os.path.abspath(__file__))
file_path = os.path.join(base_dir, "..", "data", "processed", "battery_clean.csv")

# Load data
df = pd.read_csv(file_path)
soh_values = df["SOH"].values

# Create battery instance — use real name (e.g., MIT_Cell0)
battery = Battery("MIT_Cell_0", soh_values)

# Create absolute path for log file (keep it organized!)
log_path = os.path.join(base_dir, "..", "logs", "battery_log.txt")

# Write degradation simulation to log
with open(log_path, "a") as log:
    for cycle in range(10):  # simulate 10 cycles
        soh = battery.degrade_by_data()
        if soh is not None:
            timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            log.write(f"{timestamp} | Cycle {cycle}: SOH = {soh:.2f}%\n")

