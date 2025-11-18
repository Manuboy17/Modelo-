from ultralytics import YOLO

model = YOLO("runs/detect/signlang_corregido_v3/weights/best.pt")

print("✅ Clases detectadas en el modelo:")
print(model.names)
print("Número de clases:", len(model.names))

model.export(
    format="onnx",
    opset=12,
    dynamic=False,    # usar True si quieres tamaños variables, pero 640x640 es más estable
    simplify=True
)