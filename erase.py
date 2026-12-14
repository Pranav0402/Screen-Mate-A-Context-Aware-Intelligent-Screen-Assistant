import os
import shutil

# Paths to clean
folders_to_delete = [
    "runs/obb",         # all obb training runs
    "runs/detect",      # all detect training runs
]

models_to_delete = [
    "yolov8s-obb.pt",
    "yolov8m-obb.pt",
    "yolov8l-obb.pt",
    "yolov8n-obb.pt"
]

# Delete training folders
for folder in folders_to_delete:
    if os.path.exists(folder):
        shutil.rmtree(folder)
        print(f"Deleted folder: {folder}")

# Delete unwanted models
for model in models_to_delete:
    if os.path.exists(model):
        os.remove(model)
        print(f"Deleted model: {model}")
