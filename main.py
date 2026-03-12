from google import genai
import os
from dotenv import load_dotenv
import argparse
from google.genai import types
from prompts import system_prompt
from call_function import available_functions
import json


def main():
    load_dotenv()

    api_key = os.environ.get("GEMINI_API_KEY")
    if api_key is None:
        raise RuntimeError("GEMINI_API_KEY not found. Make sure it is set in your .env file.")
    client = genai.Client(api_key=api_key)

    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()

    messages = [
        types.Content(
            role="user",
            parts=[types.Part(text=args.user_prompt)]
        )
    ]

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=messages,
        config=types.GenerateContentConfig(
            tools=[available_functions],
            system_instruction=system_prompt
        )
    )
    if response.usage_metadata is None:
        raise RuntimeError("API request failed or usage metadata missing")

    if args.verbose:
        print(f"User prompt: \n {args.user_prompt}")
        print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
        print(f"Response tokens: {response.usage_metadata.candidates_token_count}")

    # Sprawdzenie, czy model zwrócił funkcję do wywołania
    if response.function_calls:
        for func_call in response.function_calls:
            try:
                args_dict = json.loads(func_call.args)  # zamienia string JSON na dict
            except Exception:
                args_dict = func_call.args  # jeżeli nie JSON, zostawiamy oryginał
            print(f"Calling function: {func_call.name}({args_dict})")
    else:
        # Jeżeli nie ma funkcji, wypisz zwykły tekst
        if response.contents:
            for content in response.contents:
                print(content.text)


if __name__ == "__main__":
    main()
