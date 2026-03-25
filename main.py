import os
import sys
import argparse
from google import genai
from google.genai import types
from dotenv import load_dotenv

from prompts import prompt_1
from call_function import available_functions

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")
client = genai.Client(api_key=api_key)

models = [
    'gemma-3-27b-it',
    'gemini-2.5-flash-lite',
    'gemini-2.5-flash'
]

def main():
    try:
        parser = argparse.ArgumentParser(description="Chatbot")
        parser.add_argument("user_prompt", type=str, help="User prompt")
        parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
        parser.add_argument("--model", action="store", help="Model selection 1 -> n")
        args = parser.parse_args()
        # Now we can access `args.user_prompt`

        if not api_key:
            raise RuntimeError("api key not found")
        
        messages = [types.Content(
            role="user", 
            parts=[types.Part(text=args.user_prompt)]
        )]
        
        response = client.models.generate_content(
            model=models[int(args.model)-1],
            contents=args.user_prompt,
            config=types.GenerateContentConfig(
                system_instruction=prompt_1,
                tools=[available_functions],
                temperature=0
            )
        )
        meta = response.usage_metadata

        if not meta:
            raise RuntimeError("api request failed")

        # meta = None
        prompt_token_count = meta.prompt_token_count if meta else 0
        candidates_token_count = meta.candidates_token_count if meta else 0

        if args.verbose == True:
            print(f"User prompt: {args.user_prompt}\n"
                f"Prompt tokens: {prompt_token_count}\n"
                f"Response tokens: {candidates_token_count}")

        parts = response.candidates[0].content.parts

        if parts:
            for i, part in enumerate(parts):
                fc = part.function_call
                if fc:
                    print(f"Function Call: '{fc.name}' with {fc.args}")
                print(f"Response: Part[{i}] - {part.text}")
    except Exception as e:
        print(f"Error: {e}")
        sys.exit(-1)


if __name__ == "__main__":
    main()
