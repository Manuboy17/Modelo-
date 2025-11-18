from ultralytics import YOLO

model = YOLO("yolov8n.pt")  # Usar YOLOv8 Nano, muy eficiente para comenzar


# Entrena el modelo con tu dataset
results = model.train(
    data="data.yaml",      # ruta al archivo de configuración
    epochs=20,            # número de épocas
    imgsz=640,             # tamaño de imagen de entrada
    batch=16,              # tamaño del batch
    name="signlang_corregido_v3",
    device="cpu"          # usa 'cuda' para GPU, 'cpu' para CPU
)
