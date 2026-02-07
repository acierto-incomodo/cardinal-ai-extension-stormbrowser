import os
import shutil

def main():
    # Directorio base donde se encuentra este script
    base_dir = os.path.dirname(os.path.abspath(__file__))
    
    # Nombre de la carpeta destino
    target_folder_name = "cardinal-ai-extension"
    target_dir = os.path.join(base_dir, target_folder_name)

    # Lista de archivos y carpetas a excluir
    excluded_items = {
        ".git",
        ".github",
        ".gitignore",
        target_folder_name,        # Evitar copiarse a sí mismo
        os.path.basename(__file__) # Evitar copiar este script
    }

    print(f"Iniciando proceso de copia en: {base_dir}")

    # Crear la carpeta destino si no existe
    if not os.path.exists(target_dir):
        os.makedirs(target_dir)
        print(f"Carpeta creada: {target_dir}")
    else:
        print(f"Usando carpeta existente: {target_dir}")

    # Recorrer y copiar archivos
    for item in os.listdir(base_dir):
        if item in excluded_items:
            continue

        src_path = os.path.join(base_dir, item)
        dst_path = os.path.join(target_dir, item)

        try:
            if os.path.isdir(src_path):
                # Si existe la carpeta en destino, la borramos para asegurar una copia limpia
                if os.path.exists(dst_path):
                    shutil.rmtree(dst_path)
                shutil.copytree(src_path, dst_path)
                print(f"Directorio copiado: {item}")
            else:
                shutil.copy2(src_path, dst_path)
                print(f"Archivo copiado: {item}")
        except Exception as e:
            print(f"Error al copiar {item}: {e}")

    print("\n¡Proceso completado con éxito!")

if __name__ == "__main__":
    main()