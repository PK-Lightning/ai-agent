import os

def get_files_info(working_directory, directory="."):
    working_dir_path = os.path.abspath(working_directory)
    target_dir_path = os.path.abspath(os.path.join(working_directory, directory))
    if not target_dir_path.startswith(working_dir_path):
        return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
    if not os.path.isdir(target_dir_path):
        return f'Error: "{directory}" is not a directory'
    try:    
        return '\n'.join(map(
            lambda path: f' - {path}: file_size={os.path.getsize(os.path.join(target_dir_path, path))} bytes, is_dir={os.path.isdir(os.path.join(target_dir_path, path))}',
            os.listdir(target_dir_path)
            ))

    except Exception as e:
        return f'Error: {e}'