import os
import sys
from dotenv import load_dotenv
from google import genai
from google.genai import types
from functions.get_files_info import schema_get_files_info
from functions.get_file_content import schema_get_file_content
from functions.write_file import schema_write_file
from functions.run_python_file import schema_run_python_file
from functions.call_function import call_function

load_dotenv("key.env")
api_key = os.environ.get("GEMINI_API_KEY")

client = genai.Client(api_key=api_key)

def main():
    available_functions = types.Tool(
        function_declarations=[
            schema_get_files_info,
            schema_get_file_content,
            schema_write_file,
            schema_run_python_file,
        ]
    )
    system_prompt = """
    You are a helpful AI coding agent.

    When a user asks a question or makes a request, make a function call plan. You can perform the following operations:

    - List files and directories
    - Read file contents
    - Execute Python files with optional arguments
    - Write or overwrite files

    All paths you provide should be relative to the working directory. You do not need to specify the working directory in your function calls as it is automatically injected for security reasons.
    """

    print("Hello from ai-agent!")
    
    input_args = sys.argv
    if len(input_args) < 2:
        print("Prompt input required, enter prompt after main.py")
        exit(1)    
    user_prompt = input_args[1]
    cli_flags = input_args[:1:-1]
    if "--verbose" in cli_flags:
        verbose = True
    else: verbose = False
    
    messages = [
    types.Content(role="user", parts=[types.Part(text=user_prompt)]),
    ]
    
    for i in range(0,20):
        try:
            response = client.models.generate_content(
                model='gemini-2.0-flash-001', 
                contents=messages, 
                config=types.GenerateContentConfig(
                    tools=[available_functions],
                    system_instruction=system_prompt
                ),
            )
            for candidate in response.candidates:
                messages.append(candidate.content)
            
            if not response.function_calls:
                print(response.text)
                break
            if len(response.function_calls) > 0:
                for function_call_part in response.function_calls:
                    function_call_result = call_function(function_call_part, verbose = verbose)
                    if not (
                        function_call_result.parts
                        or not function_call_result.parts[0]
                    ):
                        raise Exception("fatal error, no function response")
                    if verbose:
                        print(f"-> {function_call_result.parts[0].function_response.response}")
                    messages.append(types.Content(role="user", parts=function_call_result.parts))
        
        except Exception as e:
            return print(f'error: {e}')
    
    prompt_tokens = response.usage_metadata.prompt_token_count
    response_tokens = response.usage_metadata.candidates_token_count
    if verbose == True:
        print(f"User prompt: {user_prompt}")
        print(f"Prompt tokens: {prompt_tokens}")
        print(f"Response tokens: {response_tokens}")


if __name__ == "__main__":
    main()
