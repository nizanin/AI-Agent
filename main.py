from google import genai
import os
from dotenv import load_dotenv
import argparse
from google.genai import types
from prompts import system_prompt
from call_function import available_functions
import functions.call_function as cf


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

    for _ in range(20):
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

        if response.candidates:
            for candidate in response.candidates:
                messages.append(candidate.content)

        # Sprawdzenie, czy model zwrócił funkcję do wywołania
        function_results = []
        if response.function_calls:
            for function_call in response.function_calls:
                function_call_result = cf.call_function(function_call, args.verbose)

                if not function_call_result.parts:
                    raise RuntimeError("Function call returned no parts")

                function_response = function_call_result.parts[0].function_response

                if function_response is None:
                    raise RuntimeError("Missing function_response")

                if function_response.response is None:
                    raise RuntimeError("Missing function response content")

                # zapisujemy wynik
                function_results.append(function_call_result.parts[0])

                # verbose output
                if args.verbose:
                    print(f"-> {function_response.response['result']}")
        
        else:
            # 3️⃣ FINALNA ODPOWIEDŹ MODELU
            print("\nFinal response:\n")
            print(response.text)
            break

        if function_results:
            messages.append(
                types.Content(
                    role="user",
                    parts=function_results
                )
            )
    else:
        print("Error: Agent stopped after reaching iteration limit.")
        exit(1)


if __name__ == "__main__":
    main()
