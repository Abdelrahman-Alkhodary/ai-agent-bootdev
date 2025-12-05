import os
from google.genai import types

MAX_CHAR = 10000

def get_file_content(working_directory, file_path):
    # get the working directory absolute path
    working_directory_abs = os.path.abspath(working_directory)
    # joining the directory with the abs pth of the working directory
    file_full_path = os.path.join(working_directory, file_path)
    # get the directory absolute path
    file_abs_path = os.path.abspath(file_full_path)
    
    if not file_abs_path.startswith(working_directory_abs):
        return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
    if not os.path.isfile(file_abs_path):
        return f'Error: File not found or is not a regular file: "{file_path}"'
    
    with open(file_abs_path, "r") as f:
        file_content_string = f.read(MAX_CHAR)
        
    return file_content_string

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description=(
        "Reads and returns the content of the specified file, limited to a maximum "
        "of 10,000 characters. The file path must be inside the permitted working "
        "directory. Returns an error message if the file is outside the working "
        "directory, does not exist, or is not a regular file."
    ),
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description=(
                    "The path to the file to read, relative to the working directory."
                    " Must refer to a regular file within the allowed directory."
                ),
            ),
        },
        required=["file_path"]
    ),
)
