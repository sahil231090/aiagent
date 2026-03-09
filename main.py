import os
from dotenv import load_dotenv
from google import genai

def main():
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    if api_key is None:
        raise RuntimeError("API Key is empty. Please check your env variable GEMINI_API_KEY")

    client = genai.Client(api_key=api_key)
    # model = "gemini-3.1-falsh-lite-preview"
    model = "gemini-2.5-flash"
    user_prompt = "Why is Boot.dev such a great place to learn backend development? Use one paragraph maximum."

    response = client.models.generate_content( 
            model=model,
            contents=user_prompt,
        )
    if response.usage_metadata is None:
        raise RuntimeError("Model failed to respond! Please check")

    print(f"User prompt: {user_prompt}")
    print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
    print(f"Response tokens: {response.usage_metadata.candidates_token_count}")
    print(f"Response: {response.text}")


if __name__ == "__main__":
    main()
