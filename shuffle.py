import os
import shutil
import random
from pathlib import Path
from collections import defaultdict

# Este script es compatible con Python 3.10, 3.11, 3.12, 3.13+

def reorganize_dataset_50_per_class(
    base_dir: str = r"C:\Users\Manu\Desktop\Yolo",
    test_size_per_class: int = 50,
    seed: int = 42
):
    """
    Reorganiza imágenes dejando exactamente 50 imágenes de cada clase en test.
    Compatible con Python 3.10+
    """
    
    # Extensiones de imagen válidas
    valid_extensions = {'.jpg', '.jpeg', '.png', '.bmp', '.gif', '.tiff', '.webp'}
    
    # Establecer semilla
    random.seed(seed)
    
    # Rutas de las carpetas
    base_path = Path(base_dir)
    dataset_dir = base_path / "dataset"
    train_dir = dataset_dir / "train"
    test_dir = dataset_dir / "test"
    
    # Verificar que existan las carpetas
    if not train_dir.exists():
        print(f"❌ Error: No se encontró 'dataset/train' en {base_path}")
        return
    if not test_dir.exists():
        print(f"❌ Error: No se encontró 'dataset/test' en {base_path}")
        return
    
    print("="*70)
    print("🔍 REORGANIZADOR DE DATASET - 50 IMÁGENES POR CLASE EN TEST")
    print("="*70)
    print(f"📂 Ruta base: {base_path}")
    print(f"🐍 Python version: {os.sys.version}")
    print("\n🔍 Recopilando todas las imágenes por clase...")
    
    # Recopilar imágenes organizadas por clase
    images_by_class = defaultdict(list)
    
    def collect_images_by_class(folder_path):
        for img_path in folder_path.rglob('*'):
            if img_path.is_file() and img_path.suffix.lower() in valid_extensions:
                relative_path = img_path.relative_to(folder_path)
                if len(relative_path.parts) > 1:
                    class_name = relative_path.parts[0]
                else:
                    class_name = "sin_clase"
                images_by_class[class_name].append(img_path)
    
    # Recopilar de train y test
    collect_images_by_class(train_dir)
    collect_images_by_class(test_dir)
    
    # Mostrar estado inicial
    print(f"\n📊 ESTADO INICIAL:")
    print("-" * 70)
    
    total_images = 0
    for class_name in sorted(images_by_class.keys()):
        count = len(images_by_class[class_name])
        total_images += count
        status = "✅ OK" if count >= test_size_per_class else f"⚠️  Solo {count}"
        print(f"   {class_name}: {count} imágenes {status}")
    
    print("-" * 70)
    print(f"   TOTAL: {total_images} imágenes en {len(images_by_class)} clases")
    
    if total_images == 0:
        print("❌ No se encontraron imágenes")
        return
    
    print(f"\n🎲 Mezclando y dividiendo...")
    
    # Dividir cada clase
    new_train_images = []
    new_test_images = []
    train_counts = defaultdict(int)
    test_counts = defaultdict(int)
    
    for class_name in sorted(images_by_class.keys()):
        class_images = images_by_class[class_name]
        random.shuffle(class_images)
        
        test_count = min(test_size_per_class, len(class_images))
        test_imgs = class_images[:test_count]
        train_imgs = class_images[test_count:]
        
        for img in test_imgs:
            new_test_images.append((img, class_name))
            test_counts[class_name] += 1
        
        for img in train_imgs:
            new_train_images.append((img, class_name))
            train_counts[class_name] += 1
    
    # Crear carpetas temporales
    temp_train = dataset_dir / "train_temp"
    temp_test = dataset_dir / "test_temp"
    
    print(f"\n🔄 Reorganizando {total_images} imágenes...")
    
    def move_to_temp(image_list, dest_dir, label):
        dest_dir.mkdir(exist_ok=True)
        for idx, (img_path, class_name) in enumerate(image_list, 1):
            class_dir = dest_dir / class_name
            class_dir.mkdir(exist_ok=True)
            
            dest_path = class_dir / img_path.name
            counter = 1
            while dest_path.exists():
                dest_path = class_dir / f"{img_path.stem}_{counter}{img_path.suffix}"
                counter += 1
            
            shutil.copy2(img_path, dest_path)
            
            if idx % 200 == 0:
                print(f"   {label}: {idx}/{len(image_list)} procesadas...")
        
        print(f"   ✅ {label}: {len(image_list)} completadas")
    
    move_to_temp(new_train_images, temp_train, "Train")
    move_to_temp(new_test_images, temp_test, "Test")
    
    print("\n🗑️  Eliminando carpetas antiguas...")
    shutil.rmtree(train_dir)
    shutil.rmtree(test_dir)
    
    print("✨ Renombrando carpetas...")
    temp_train.rename(train_dir)
    temp_test.rename(test_dir)
    
    # Resumen final
    print(f"\n{'='*70}")
    print(f"📊 RESUMEN FINAL:")
    print('='*70)
    print(f"{'Clase':<8} {'Train':<10} {'Test':<10} {'Total':<10}")
    print('-'*70)
    
    total_train = 0
    total_test = 0
    
    for class_name in sorted(test_counts.keys()):
        t_train = train_counts[class_name]
        t_test = test_counts[class_name]
        total_train += t_train
        total_test += t_test
        print(f"{class_name:<8} {t_train:<10} {t_test:<10} {t_train + t_test:<10}")
    
    print('-'*70)
    print(f"{'TOTAL':<8} {total_train:<10} {total_test:<10} {total_train + total_test:<10}")
    print('='*70)
    
    print(f"\n✅ ¡COMPLETADO!")
    print(f"   📁 Train: {total_train} imágenes")
    print(f"   📁 Test:  {total_test} imágenes")
    print(f"   🎯 ~{test_size_per_class} por clase en test")


if __name__ == "__main__":
    print("\n🚀 Iniciando...\n")
    
    reorganize_dataset_50_per_class(
        base_dir=r"C:\Users\Manu\Desktop\Yolo",
        test_size_per_class=50,
        seed=42
    )
    
    print("\nPresiona Enter para salir...")
    input()
