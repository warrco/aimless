import os
import sys
from dotenv import load_dotenv
from google import genai
from google.genai import types
from prompts import system_prompt
from config import MAX_ITERS
from call_function import available_functions, call_function

def main():
    load_dotenv()
    args = sys.argv[1:]

    if not args:
        print("Aimless Coder Assistant")
        print('\nUsage: python main.py "your prompt here [--verbose]"')
        print('Example: python main.py "Vibe code a stock monitor for me."')
        sys.exit(1)

    is_verbose = "--verbose" in args
    prompt_args = [item for item in args if not item.startswith("--")]
    user_prompt = " ".join(prompt_args)

    api_key = os.environ.get("GEMINI_API_KEY")
    client = genai.Client(api_key=api_key)

    messages = [
        types.Content(role="user", parts=[types.Part(text=user_prompt)])
    ]

    iters = 0
    while True:
        iters += 1
        if iters > MAX_ITERS:
            print(f"Maximum iterations ({MAX_ITERS}) reached.")
            sys.exit(1)

        try:
            response = generate_content(client, messages, user_prompt, is_verbose)
            if response:
                print("Final response:")
                print(response)
                break
        except Exception as e:
            print(f"Error in generate_content: {e}")
    
def generate_content(client, messages, user_prompt, is_verbose):

    response = client.models.generate_content(
        model='gemini-2.0-flash-001', 
        contents=messages,
        config=types.GenerateContentConfig(
            tools=[available_functions], system_instruction=system_prompt
        ),
    )

    if is_verbose:
        print("User prompt:", user_prompt)
        print("Prompt tokens:", response.usage_metadata.prompt_token_count)
        print("Response tokens:", response.usage_metadata.candidates_token_count)

    if response.candidates:
        for candidate in response.candidates:
            function_call_content = candidate.content
            messages.append(function_call_content)

    if not response.function_calls:
        return response.text 
    
    function_responses = []
    for function_call_part in response.function_calls:
        function_call_result = call_function(function_call_part, is_verbose)

        if (
            not function_call_result.parts[0].function_response
            or not function_call_result.parts
        ):
            raise Exception(f"No response from called function: {function_call_part}")
        
        if is_verbose:
            print(f"-> {function_call_result.parts[0].function_response.response}")
        function_responses.append(function_call_result.parts[0])

    if not function_responses:
        raise Exception("no function responses generated, exiting.")
    
    messages.append(types.Content(role="user", parts=function_responses))

if __name__ == "__main__":
    main()
