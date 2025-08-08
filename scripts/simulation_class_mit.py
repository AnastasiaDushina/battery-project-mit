from simulation_class import Battery  
import pandas as pd
import os

# Get the absolute path to the data file (clean version)
base_dir = os.path.dirname(os.path.abspath(__file__))
file_path = os.path.join(base_dir, "..", "data", "processed", "battery_clean.csv")

df = pd.read_csv(file_path)
print(df.head(10)) 

b = Battery("MIT_Cell_0", df["SOH"].values)

for _ in range(100):
    b.degrade_by_data()
