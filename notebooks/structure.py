import os

folders = [
    "data/raw",
    "data/processed",
    "scripts",
    "logs",
    "plots",
    "notebooks"
]

base = "battery_project"

for folder in folders:
    os.makedirs(os.path.join(base, folder), exist_ok=True)

print("✅ Folder structure created.")
