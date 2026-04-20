import os
import shutil

def get_usb_mount_point():
    """Busca el punto de montaje de la USB basándose en la ubicación del script."""
    return os.path.dirname(os.path.abspath(__file__))

def copy_files_to_usb(source, destination, extensions):
    """Copia archivos a la USB en carpetas por extensión."""
    try:
        for root, _, files in os.walk(source):
            for file in files:
                for ext in extensions:
                    if file.lower().endswith(ext):
                        ext_folder = os.path.join(destination, ext.lstrip('.'))
                        if not os.path.exists(ext_folder):
                            os.makedirs(ext_folder)
                        
                        source_file = os.path.join(root, file)
                        destination_file = os.path.join(ext_folder, file)
                        try:
                            shutil.copy2(source_file, destination_file)
                            print(f'Copiado: {source_file} -> {destination_file}')
                        except PermissionError:
                            print(f'Permiso denegado: {source_file}')
                        except Exception as e:
                            print(f'Error copiando {source_file}: {e}')
    except KeyboardInterrupt:
        print("\nCopia detenida por el usuario.")

def select_extensions():
    """Permite al usuario seleccionar las extensiones a copiar o salir."""
    available_extensions = [
        '.jpg', '.png', '.gif', '.bmp', '.svg', '.jpeg',
        '.txt', '.pdf', '.docx', '.xlsx', '.pptx', '.odt', '.ods', '.odp',
        '.mp3', '.wav', '.aac', '.flac', '.ogg',
        '.mp4', '.mkv', '.avi', '.mov', '.wmv', '.flv',
        '.zip', '.rar', '.7z', '.tar', '.gz',
        '.exe', '.msi', '.apk', '.iso'
    ]
    print("Seleccione las extensiones que desea copiar (o escriba 'salir' para cancelar):")
    for i, ext in enumerate(available_extensions, start=1):
        print(f"{i}. {ext}")
    
    while True:
        choices = input("Ingrese los números separados por comas: ")
        if choices.strip().lower() == 'salir':
            print("Saliendo del programa.")
            exit()
        
        selected = []
        try:
            selected = [available_extensions[int(choice) - 1] for choice in choices.split(',') if choice.strip().isdigit() and 1 <= int(choice) <= len(available_extensions)]
            if selected:
                break
            else:
                print("Entrada inválida. Intente de nuevo.")
        except (ValueError, IndexError):
            print("Entrada inválida. Intente de nuevo.")
    
    return selected

def main():
    """Ejecuta la copia de archivos cuando se inicia el script desde la USB."""
    usb_path = get_usb_mount_point()
    print(f'Ejecutando desde la USB en: {usb_path}')
    extensions = select_extensions()
    copy_files_to_usb('C:\\', usb_path, extensions)
    print("Copia completada.")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nPrograma detenido manualmente.")
