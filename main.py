import os
import argparse
from dotenv import load_dotenv
from google import genai
from google.genai import types

def main():
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    if api_key is None:
        raise RuntimeError("API Key is empty. Please check your env variable GEMINI_API_KEY")

    client = genai.Client(api_key=api_key)
    # model = "gemini-3.1-falsh-lite-preview"
    model = "gemini-2.5-flash"
    
    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")

    args = parser.parse_args()

    #user_prompt = "Why is Boot.dev such a great place to learn backend development? Use one paragraph maximum."
    #user_prompt = args.user_prompt

    messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]

    response = client.models.generate_content( 
            model=model,
            contents=messages,
        )
    if response.usage_metadata is None:
        raise RuntimeError("Model failed to respond! Please check")
    if args.verbose:
        print(f"User prompt: {args.user_prompt}")
        print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
        print(f"Response tokens: {response.usage_metadata.candidates_token_count}")
    print(f"Response: {response.text}")


if __name__ == "__main__":
    main()
