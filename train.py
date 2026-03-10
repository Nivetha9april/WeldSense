
from ultralytics import YOLO 


model=YOLO("yolov8n.pt")

results = model.train(data="config.yaml",epochs=5,imgsz=640)