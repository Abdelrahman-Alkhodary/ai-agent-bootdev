from functions.get_file_content import get_file_content
from functions.get_files_info import get_files_info
from functions.run_python_file import run_python_file
from functions.write_file import write_file
from google.genai import types


def call_function(function_call_part, verbose=False):
    function_name = function_call_part.name
    if verbose:
        print(f"Calling function: {function_name}({function_call_part.args})")
    else:
        print(f" - Calling function: {function_name}")
        
    if function_name == "get_file_content":
        function_result = get_file_content(
            working_directory='./calculator',
            file_path=function_call_part.args['file_path']
        )
        return types.Content(
            role="tool",
            parts=[
                types.Part.from_function_response(
                    name=function_name,
                    response={"result": function_result},
                )
            ],
        )
    elif function_name == "get_files_info":
        function_result = get_files_info(
            working_directory="./calculator",
            directory=function_call_part.args['directory']
        )
        return types.Content(
            role="tool",
            parts=[
                types.Part.from_function_response(
                    name=function_name,
                    response={"result": function_result},
                )
            ],
        )
    elif function_name == "run_python_file":
        function_result = run_python_file(
            working_directory='./calculator',
            file_path=function_call_part.args['file_path'],
            args=function_call_part.args['args']
        )
        return types.Content(
            role="tool",
            parts=[
                types.Part.from_function_response(
                    name=function_name,
                    response={"result": function_result},
                )
            ],
        )
    elif function_name == "write_file":
        function_result = write_file(
            working_directory='./calculator',
            file_path=function_call_part.args['file_path'],
            content=function_call_part.args['content']
        )
        return types.Content(
            role="tool",
            parts=[
                types.Part.from_function_response(
                    name=function_name,
                    response={"result": function_result},
                )
            ],
        )
    else:
        return types.Content(
            role="tool",
            parts=[
                types.Part.from_function_response(
                    name=function_name,
                    response={"error": f"Unknown function: {function_name}"},
                )
            ],
        )