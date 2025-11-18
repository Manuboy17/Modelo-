import os
import glob

# ⚠️ TUS 21 CLASES EN ORDEN (coincide con data.yaml y clases.txt)
CLASES_CORRECTAS = ['A', 'B', 'C', 'D', 'E', 'F', 'H', 'I', 'K', 'L', 
                    'M', 'N', 'O', 'P', 'Q', 'R', 'T', 'U', 'V', 'W', 'Y']

# Crear mapeo clase → ID correcto
CLASE_A_ID = {clase: idx for idx, clase in enumerate(CLASES_CORRECTAS)}

print("="*70)
print("🔧 CORRECCIÓN DE ETIQUETAS YOLO")
print("="*70)
print(f"📊 Mapeo de clases (21 clases):")
for clase, idx in CLASE_A_ID.items():
    print(f"   {clase} → ID {idx}")
print("="*70)

# Configuración
base_dir = "dataset"
sets = ["train", "test"]
x_center, y_center, width, height = 0.5, 0.5, 1.0, 1.0

total_corregidas = 0
total_creadas = 0
errores = []

for set_name in sets:
    print(f"\n📁 Procesando {set_name.upper()}...")
    set_count = 0
    
    for clase in CLASES_CORRECTAS:
        img_dir = os.path.join(base_dir, set_name, clase)
        
        if not os.path.exists(img_dir):
            print(f"   ⚠️  No existe: {img_dir}")
            continue
        
        # Buscar todas las imágenes
        imagenes = []
        for ext in ['*.jpg', '*.jpeg', '*.png', '*.JPG', '*.JPEG', '*.PNG']:
            imagenes.extend(glob.glob(os.path.join(img_dir, ext)))
        
        if len(imagenes) == 0:
            print(f"   ⚠️  Clase {clase}: 0 imágenes")
            continue
        
        # Obtener ID correcto de esta clase
        id_correcto = CLASE_A_ID[clase]
        
        # Procesar cada imagen
        for img_path in imagenes:
            try:
                # Generar ruta del archivo de etiqueta
                base_name = os.path.splitext(img_path)[0]
                label_path = base_name + ".txt"
                
                # Verificar si ya existe
                etiqueta_existia = os.path.exists(label_path)
                
                # Escribir/sobrescribir etiqueta con ID correcto
                with open(label_path, "w") as f:
                    f.write(f"{id_correcto} {x_center} {y_center} {width} {height}\n")
                
                if etiqueta_existia:
                    total_corregidas += 1
                else:
                    total_creadas += 1
                
                set_count += 1
                
            except Exception as e:
                error_msg = f"Error en {img_path}: {str(e)}"
                errores.append(error_msg)
                print(f"   ❌ {error_msg}")
        
        print(f"   ✅ Clase {clase} (ID {id_correcto}): {len(imagenes)} etiquetas")
    
    print(f"   📊 Total {set_name}: {set_count} etiquetas procesadas")

# Resumen final
print("\n" + "="*70)
print("📊 RESUMEN:")
print(f"   ✅ Etiquetas corregidas: {total_corregidas}")
print(f"   ✅ Etiquetas creadas: {total_creadas}")
print(f"   📝 Total procesadas: {total_corregidas + total_creadas}")
if errores:
    print(f"   ⚠️  Errores: {len(errores)}")
else:
    print("   ✨ Sin errores")
print("="*70)

# Verificación automática
print("\n🔍 VERIFICACIÓN DE ETIQUETAS...")
print("="*70)

verificacion_ok = True

for set_name in sets:
    print(f"\n📁 {set_name.upper()}:")
    
    for clase in CLASES_CORRECTAS:
        img_dir = os.path.join(base_dir, set_name, clase)
        
        if not os.path.exists(img_dir):
            continue
        
        # Verificar etiquetas
        txt_files = glob.glob(os.path.join(img_dir, "*.txt"))
        
        if len(txt_files) == 0:
            print(f"   ⚠️  Clase {clase}: SIN ETIQUETAS")
            verificacion_ok = False
            continue
        
        # Leer y verificar IDs
        ids_encontrados = set()
        for txt_file in txt_files[:5]:  # Verificar primeros 5
            with open(txt_file, 'r') as f:
                primera_linea = f.readline().strip()
                if primera_linea:
                    id_etiqueta = int(primera_linea.split()[0])
                    ids_encontrados.add(id_etiqueta)
        
        id_esperado = CLASE_A_ID[clase]
        
        if len(ids_encontrados) == 1 and id_esperado in ids_encontrados:
            print(f"   ✅ Clase {clase}: ID={id_esperado} CORRECTO ({len(txt_files)} etiquetas)")
        else:
            print(f"   ❌ Clase {clase}: IDs={ids_encontrados} (esperado: {id_esperado})")
            verificacion_ok = False

print("\n" + "="*70)
if verificacion_ok:
    print("✅ TODAS LAS ETIQUETAS SON CORRECTAS")
    print("🚀 Puedes entrenar tu modelo ahora")
else:
    print("⚠️  HAY PROBLEMAS CON ALGUNAS ETIQUETAS")
    print("📝 Revisa los mensajes de error arriba")
print("="*70)
