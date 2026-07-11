import os
import shutil

def clear_pycache_and_migrations(directory):
    # Recorre todos los elementos en el directorio dado
    for root, dirs, files in os.walk(directory):
        # Evitar la carpeta .env
        if 'env' in dirs:
            dirs.remove('env')  # Esto evita que se recorra la carpeta .env

        # Solo proceder si estamos en una carpeta de aplicación
        if 'migrations' in dirs:
            migrations_path = os.path.join(root, 'migrations')

            # Eliminar archivos de migraciones, excepto __init__.py
            for migration_file in os.listdir(migrations_path):
                if migration_file != '__init__.py':
                    file_path = os.path.join(migrations_path, migration_file)
                    if os.path.isfile(file_path):
                        os.remove(file_path)
                        print(f'Eliminado: {file_path}')

            # También eliminar __pycache__ dentro de la carpeta migrations
            pycache_migrations_path = os.path.join(migrations_path, '__pycache__')
            if os.path.exists(pycache_migrations_path):
                shutil.rmtree(pycache_migrations_path)
                print(f'Eliminado: {pycache_migrations_path}')

        # Eliminar __pycache__ en cualquier parte del proyecto
        for dir_name in dirs:
            if dir_name == '__pycache__':
                pycache_path = os.path.join(root, dir_name)
                shutil.rmtree(pycache_path)
                print(f'Eliminado: {pycache_path}')

if __name__ == '__main__':
    # Obtiene la ruta del directorio actual (donde está manage.py)
    project_directory = os.path.dirname(os.path.abspath(__file__))
    clear_pycache_and_migrations(project_directory)