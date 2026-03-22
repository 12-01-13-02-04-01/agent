import os
import argparse
from google import genai
from google.genai import types
from dotenv import load_dotenv

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")
client = genai.Client(api_key=api_key)

def main():
    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()
    # Now we can access `args.user_prompt`

    if not api_key:
        raise RuntimeError("api key not found")
    
    messages = [types.Content(
        role="user", 
        parts=[types.Part(text=args.user_prompt)]
    )]
    
    response = client.models.generate_content(
        model='gemma-3-27b-it',
        contents=args.user_prompt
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
        
    print(f"Response:\n\t{response.text}")


if __name__ == "__main__":
    main()
