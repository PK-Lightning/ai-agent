import os
import config
from google.genai import types

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Returns a string of the file contents in the specified file path, up to 10,000 characters, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The path to the file to read, relative to the working directory.",
            ),
        },
    ),
)

def get_file_content(working_directory, file_path):
    working_dir_path = os.path.abspath(working_directory)
    target_file_path = os.path.abspath(os.path.join(working_directory, file_path))
    
    if not target_file_path.startswith(working_dir_path):
        return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
    if not os.path.isfile(target_file_path):
        return f'Error: File not found or is not a regular file: "{file_path}"'
        
    try:
        with open(target_file_path, "r") as f:
            file_content_string = f.read(config.MAX_CHARS)
        if len(file_content_string) == config.MAX_CHARS:
            return file_content_string + f' [...File "{file_path}" truncated at 10000 characters]'
        return file_content_string
    
    except Exception as e:
            return f'Error: {e}'