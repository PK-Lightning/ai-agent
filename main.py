import os
import sys
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv("key.env")
api_key = os.environ.get("GEMINI_API_KEY")

client = genai.Client(api_key=api_key)

def main():
    input_args = sys.argv
    print("Hello from ai-agent!")
    if len(input_args) < 2:
        print("Prompt input required, enter prompt after main.py")
        exit(1)  
    user_prompt = input_args[1]
    messages = [
    types.Content(role="user", parts=[types.Part(text=user_prompt)]),
    ]
    cli_flags = input_args[:1:-1]
    response = client.models.generate_content(
    model='gemini-2.0-flash-001', contents=messages,
    )
    print(response.text)
    prompt_tokens = response.usage_metadata.prompt_token_count
    response_tokens = response.usage_metadata.candidates_token_count
    if "--verbose" in cli_flags:
        print(f"User prompt: {user_prompt}")
        print(f"Prompt tokens: {prompt_tokens}")
        print(f"Response tokens: {response_tokens}")


if __name__ == "__main__":
    main()
