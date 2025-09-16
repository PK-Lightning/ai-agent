from get_file_content import get_file_content
from get_files_info import get_files_info
from write_file import write_file
from run_python_file import run_python_file
from google.genai import types

def call_function(function_call_part, verbose=False):
    if verbose == True:
        print(f"Calling function: {function_call_part.name}({function_call_part.args})")
    else:
        print(f" - Calling function: {function_call_part.name}")
    functions = {
        'get_file_content': get_file_content('./calculator', **function_call_part.args),
        'get_files_info': get_files_info('./calculator', **function_call_part.args),
        'write_file': write_file('./calculator', **function_call_part.args),
        'run_python_file': run_python_file('./calculator', **function_call_part.args),        
    }
    function_result = functions.get(function_call_part.name)
    if function_call_part.name not in functions:
        return types.Content(
            role="tool",
            parts=[
                types.Part.from_function_response(
                    name=function_call_part.name,
                    response={"error": f"Unknown function: {function_call_part.name}"},
                )
            ],
        )
    else:
        return types.Content(
            role="tool",
            parts=[
                types.Part.from_function_response(
                    name=function_call_part.name,
                    response={"result": function_result},
                )
            ],
        )