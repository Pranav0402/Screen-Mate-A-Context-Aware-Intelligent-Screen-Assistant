# check_dataset.py
import os
from glob import glob
root = "ui_dataset"
images = glob(os.path.join(root, "images", "**", "*.jpg"), recursive=True) + \
         glob(os.path.join(root, "images", "**", "*.png"), recursive=True)
missing = []
bad = []
for im in images[:200]:  # check first 200 quickly
    lab = os.path.splitext(im.replace(os.sep + "images" + os.sep, os.sep + "labels" + os.sep))[0] + ".txt"
    if not os.path.exists(lab):
        missing.append((im, lab))
    else:
        with open(lab, "r", encoding="utf-8") as f:
            for line in f:
                parts = line.strip().split()
                if len(parts) < 5:
                    bad.append((lab, line.strip()))
                else:
                    # check floats in 0..1
                    try:
                        cls = int(parts[0])
                        nums = list(map(float, parts[1:5]))
                        if any(x < 0 or x > 1 for x in nums):
                            bad.append((lab, line.strip()))
                    except Exception as e:
                        bad.append((lab, line.strip(), str(e)))

print("Checked", len(images[:200]))
print("Missing label pairs:", len(missing))
if missing: print(missing[:5])
print("Bad label lines:", len(bad))
if bad: print(bad[:5])
