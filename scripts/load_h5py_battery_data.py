import h5py
import numpy as np
import pandas as pd
import os

# Get the absolute path to the data file (clean version)
base_dir = os.path.dirname(os.path.abspath(__file__))
file_path = os.path.join(base_dir, "..", "data", "raw", "2017-05-12_batchdata_updated_struct_errorcorrect.mat")


with h5py.File(file_path, "r") as f:
    summary = f["batch"]["summary"]

    # Access the summary structure for cell 0
    cell_summary_ref = summary[0][0]
    cell_summary = f[cell_summary_ref]

    # ✅ Read QDischarge directly (it's already a dataset)
    qd_data = cell_summary["QDischarge"][()]
    qd = np.squeeze(qd_data)

# Create dataframe
cycles = np.arange(1, len(qd) + 1)
df = pd.DataFrame({
    "cycle": cycles,
    "discharge_capacity_ah": qd
})
df["SOH"] = df["discharge_capacity_ah"] / df["discharge_capacity_ah"].max() * 100

# Overview
print(df.head(10))
print(df.tail(10))
print(df.describe)

# Get path to processed data folder
processed_dir = os.path.join(base_dir, "..", "data", "processed")

# Create the folder if it doesn't exist
os.makedirs(processed_dir, exist_ok=True)

# Full path to save the cleaned CSV
output_path = os.path.join(processed_dir, "battery_clean.csv")

# Save the file
df.to_csv(output_path, index=False)
print(f"✅ battery_clean.csv saved to {output_path}")

