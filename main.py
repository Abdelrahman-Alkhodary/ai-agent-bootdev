import os
from dotenv import load_dotenv
from google import genai
from google.genai import types
import argparse
from functions.get_file_content import schema_get_file_content
from functions.get_files_info import schema_get_files_info
from functions.run_python_file import schema_run_python_file
from functions.write_file import schema_write_file
from functions.call_function import call_function


def main():
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    client = genai.Client(api_key=api_key)

    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()
    
    system_prompt = """
    You are a helpful AI coding agent.

    When a user asks a question or makes a request, make a function call plan. You can perform the following operations:

    - List files and directories
    - Read file contents
    - Execute Python files with optional arguments
    - Write or overwrite files

    All paths you provide should be relative to the working directory. You do not need to specify the working directory in your function calls as it is automatically injected for security reasons.
    """
    user_prompt = args.prompt
    messages = [
        types.Content(role="user", parts=[types.Part(text=user_prompt)])
    ]
    
    available_functions = types.Tool(
        function_declarations=[
            schema_write_file,
            schema_get_file_content,
            schema_get_files_info,
            schema_run_python_file
        ]
    )
    
    # loop over the model responses
    for _ in range(20):
        try:
            response = client.models.generate_content(
                model="gemini-2.5-flash",
                contents=messages,
                config=types.GenerateContentConfig(
                    system_instruction=system_prompt,
                    tools=[available_functions]
                )
            )
        except Exception as e:
            print(f"Error generating content: {e}")
            continue
        
        for candidate in response.candidates:
            messages.append(types.Content(role="model", parts=candidate.content.parts))
        
        # if args.verbose:
        #     print(f"User prompt: {user_prompt}")
        #     print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
        #     print(f"Response tokens: {response.usage_metadata.candidates_token_count}")

        # text_response = response.text
        # print(f"Response: {text_response}")
        
        # print(f'function call list: {response.function_calls}')
        function_calls_list = []
        if response.function_calls:
            for function_call_part in response.function_calls:
                # print(f"Calling function: {function_call_part.name}({function_call_part.args})")
                call_function_result = call_function(function_call_part=function_call_part, verbose=args.verbose)
                if call_function_result.parts[0].function_response.response:
                    function_calls_list.append(call_function_result.parts[0])
                # Correct: Appends the structured function_response part directly
                    messages.append(types.Content(role="user", parts=[call_function_result.parts[0]]))
                    if args.verbose:
                        print(f"-> {call_function_result.parts[0].function_response.response}")
                else:
                    raise RuntimeError("Error: ")
        else:
            # Print the text response to the user
            print(f"Final Response: {response.text}")
            break
        


if __name__ == "__main__":
    main()
