🔗 [View this project on GitHub] https://github.com/AnastasiaDushina/battery-project-mit.git

# 🔋 MIT-Stanford Battery Degradation Analysis

This project analyzes real-world lithium-ion battery degradation data from the **MIT-Stanford Battery Archive**.  
It extracts discharge capacity per cycle, computes the **State of Health (SOH)**, simulates degradation, and visualizes battery aging across time.

---

📁 Folder Structure

battery_project_mit/
├── data/
│ ├── raw/ # Original .mat dataset
│ └── processed/ # Cleaned CSV with SOH data
├── scripts/
│ ├── load_h5py_battery_data.py
│ ├── simulation_class.py
│ ├── simulation_class_mit.py
│ └── plot_cycle_soh_mit.py
├── logs/
│ └── battery_log.txt
├── plots/
│ └── soh_degradation_plot.png
├── notebooks/
│ └── mit_analysis.ipynb (optional)
└── README.md # ← This file


🚀 How to Run

1. ✅ Convert `.mat` to `.csv`
Extract SOH data from MIT `.mat` file using:

python scripts/load_h5py_battery_data.py

This will generate:

data/processed/battery_clean.csv

2. ✅ Run Battery Simulation
Simulate SOH degradation across cycles and write logs:

python scripts/simulation_class_mit.py

This will create:

logs/battery_log.txt

3. ✅ Plot SOH vs Cycle
Generate a degradation curve:

python scripts/plot_cycle_soh_mit.py

Output saved to:

plots/soh_degradation_plot.png

🔍 Project Highlights
📥 Load scientific .mat files with h5py

🔢 Extract and normalize discharge capacity data

🔋 Model battery behavior using Python classes

📊 Visualize degradation and simulate EOL (End of Life)

📝 Log each degradation step with timestamps

📂 Modular project structure (ready for GitHub)


📦 Dataset Info
This project uses the **MIT-Stanford Battery Degradation Dataset**, rehosted on Kaggle for ease of access:

Data-Driven Prediction of Battery Cycle Life (by Hun Park)
(https://www.kaggle.com/datasets/itshpark/data-driven-prediction-of-battery-cycle)

The dataset includes 124 lithium-ion battery cells cycled under various fast-charging conditions, with detailed cycle life, temperature, voltage, and capacity data.

File: 2017-05-12_batchdata_updated_struct_errorcorrect.mat

Cell Used: cell[0]

Discharge Metric: QDischarge → converted to SOH

Output: battery_clean.csv with cycle, capacity, and SOH


🧠 What You Learn from This Project
✅ Data extraction from .mat files
✅ State of Health (SOH) computation
✅ Python class design (Battery)
✅ Simulation + log writing
✅ Data visualization with matplotlib
✅ Clean project architecture for real-world use

🔗 GitHub-Link

https://github.com/anastasia-research/battery-project-mit


🧑‍💻 Author
Anastasia Dushina
Researcher & Python enthusiast focused on battery degradation modeling.
[https://www.linkedin.com/in/anastasia-dushina-45609811b/]

📎 License
This project is for academic and personal learning purposes only.
Battery data © MIT-Stanford Battery Archive.


