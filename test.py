from ultralytics import YOLO

model = YOLO("ui_best.pt")

metrics = model.val(
    data="ui_dataset/data.yaml"   # ✅ YOUR LOCAL PATH
)

print(metrics)