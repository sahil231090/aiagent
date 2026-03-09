import os
from dotenv import load_dotenv
from google import genai

def main():
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    if api_key is None:
        raise RuntimeError("API Key is empty. Please check your env variable GEMINI_API_KEY")

    client = genai.Client(api_key=api_key)

    response = client.models.generate_content(
            #model="gemini-3.1-flash-lite", 
            model="gemini-2.5-flash",
            contents="Why is Boot.dev such a great place to learn backend development? Use one paragraph maximum."
        )

    print(f"Response: {response.text}")


if __name__ == "__main__":
    main()
