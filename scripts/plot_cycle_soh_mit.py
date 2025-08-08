import pandas as pd
import matplotlib.pyplot as plt
import os

# Construct full path to the file
base_dir = os.path.dirname(os.path.abspath(__file__))
file_path = os.path.join(base_dir, "..", "data", "processed", "battery_clean.csv")

# Load the data
df = pd.read_csv(file_path)

# Plot
plt.plot(df["cycle"], df["SOH"])
plt.title("Battery Degradation (SOH vs Cycle)")
plt.xlabel("Cycle")
plt.ylabel("State of Health (SOH) %")
plt.grid(True)
plt.axhline(80, color='red', linestyle='--', label='EOL Threshold (80%)')
plt.legend()
plt.show()


