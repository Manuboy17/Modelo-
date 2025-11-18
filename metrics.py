import pandas as pd
import matplotlib.pyplot as plt

# Cargar tu archivo CSV (ajusta el nombre si es necesario)
df = pd.read_csv('runs/detect/signlang_corregido_v3/results.csv')

precision = df['metrics/precision(B)']
recall = df['metrics/recall(B)']
f1_score = 2 * (precision * recall) / (precision + recall)
map50 = df['metrics/mAP50(B)']
epochs = df['epoch']

# 1. F1 Score
plt.figure(figsize=(8, 4))
plt.plot(epochs, f1_score, marker='o', color='#0066CC')
plt.title('F1 Score por epoch')
plt.xlabel('Epoch')
plt.ylabel('F1 Score')
plt.ylim(0.6, 1.03)
plt.grid(True)
plt.tight_layout()
plt.savefig('grafico_f1.png')
plt.show()

# 2. Precisión
plt.figure(figsize=(8, 4))
plt.plot(epochs, precision, marker='s', color='#009933')
plt.title('Precisión por epoch')
plt.xlabel('Epoch')
plt.ylabel('Precisión')
plt.ylim(0.6, 1.03)
plt.grid(True)
plt.tight_layout()
plt.savefig('grafico_precision.png')
plt.show()

# 3. Recall
plt.figure(figsize=(8, 4))
plt.plot(epochs, recall, marker='^', color='#FF6600')
plt.title('Recall por epoch')
plt.xlabel('Epoch')
plt.ylabel('Recall')
plt.ylim(0.6, 1.03)
plt.grid(True)
plt.tight_layout()
plt.savefig('grafico_recall.png')
plt.show()

# 4. mAP50
plt.figure(figsize=(8, 4))
plt.plot(epochs, map50, marker='D', color='#9900CC')
plt.title('mAP50 por epoch')
plt.xlabel('Epoch')
plt.ylabel('mAP50')
plt.ylim(0.6, 1.03)
plt.grid(True)
plt.tight_layout()
plt.savefig('grafico_map50.png')
plt.show()
