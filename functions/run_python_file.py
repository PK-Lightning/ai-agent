import os
import subprocess
from google.genai import types

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Runs the python file with the specified file path, and optional additional arguments, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The path to the python file to run, relative to the working directory.",
            ),
            "args": types.Schema(
                type=types.Type.STRING,
                description="Optional arguments to pass the the python file. This should be a list of one or more strings, if provided at all, eg. ['5+5']",
            ),
        },
    ),
)

def run_python_file(working_directory, file_path, args=[]):
    working_dir_path = os.path.abspath(working_directory)
    target_file_path = os.path.abspath(os.path.join(working_directory, file_path))
    if not target_file_path.startswith(working_dir_path):
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
    if not os.path.isfile(target_file_path):
        return f'Error: File "{file_path}" not found.'
    if not target_file_path.endswith('.py'):
        return f'Error: "{file_path}" is not a Python file.'
    
    try:
        # script_to_run = [f'uv run {target_file_path}']
        args_to_run = ['uv', 'run'] + [target_file_path] + args
        subprocess.run(['chmod', '+x', target_file_path])
        result = subprocess.run(args_to_run, capture_output=True, timeout=30, )
        output_string = f'STDOUT: {result.stdout}\nSTDERR: {result.stderr}'
        returncode = f'Process exited with code {result.returncode}'
        if result.stdout is None:
            return 'No output produced.'
        if result.returncode == 0:
            return output_string
        return '\n'.join([output_string, returncode])
        
    except Exception as e:
        return f'Error: {e}'