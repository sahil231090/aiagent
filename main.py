import os
import sys
import argparse
from dotenv import load_dotenv
from google import genai
from google.genai import types
from prompts import system_prompt
from call_function import available_functions, call_function


load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")
if api_key is None:
    raise RuntimeError("API Key is empty. Please check your env variable GEMINI_API_KEY")


client = genai.Client(api_key=api_key)
# model = "gemini-3.1-falsh-lite-preview"
model = "gemini-2.5-flash"

config = types.GenerateContentConfig(
    tools=[available_functions],
    system_instruction=system_prompt, 
    temperature=0)

def model_call(messages, verbose):

    response = client.models.generate_content( 
            model=model,
            contents=messages,
            config=config,
        )
    
    if response.candidates:
        for candidate in response.candidates:
            messages.append(candidate.content)
    
    if response.function_calls is not None:
        function_responses = []
        for function_call in response.function_calls:
            result = call_function(function_call, verbose)
            if (
                not result.parts
                or not result.parts[0].function_response
                or not result.parts[0].function_response.response
            ):
                raise RuntimeError(f"Empty function response for {function_call.name}")
            if verbose:
                print(f"-> {result.parts[0].function_response.response}")
            function_responses.append(result.parts[0])
                
            messages.append(types.Content(role="user", 
                            parts=function_responses))
        return messages, False
    else:
        return response.text, True
    

def main():

    
    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")

    args = parser.parse_args()

    #user_prompt = "Why is Boot.dev such a great place to learn backend development? Use one paragraph maximum."
    #user_prompt = args.user_prompt

    messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]


    for _ in range(10):
        messages, break_flag = model_call(messages, args.verbose)
        if break_flag:
            print(f"Final Response: \n{messages}")
            sys.exit(0)
        
    sys.exit(1)

    '''
    response = client.models.generate_content( 
            model=model,
            contents=messages,
            config=config,
        )
    
    function_call_result_list = []
    if response.usage_metadata is None:
        raise RuntimeError("Model failed to respond! Please check")
    if response.function_calls is not None:
        for function_call in response.function_calls:
            #print(f"Calling function: {function_call.name}({function_call.args})")
            function_call_result = call_function(function_call, args.verbose)
            
            if function_call_result.parts[0].function_response is None:
                raise Exception(f"Error: function call {function_call.name}({function_call.args}) failed!")
            if function_call_result.parts[0].function_response.response is None:
                raise Exception(f"Error: function call response {function_call.name}({function_call.args}) is None!")
            function_call_result_list.append(function_call_result.parts[0])
            if args.verbose:
                print(f"-> {function_call_result.parts[0].function_response.response}")

    if args.verbose:
        print(f"User prompt: {args.user_prompt}")
        print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
        print(f"Response tokens: {response.usage_metadata.candidates_token_count}")
    print(f"Response: {response.text}")
    '''

if __name__ == "__main__":
    main()
