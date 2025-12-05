import os
from google.genai import types


def get_files_info(working_directory, directory='.'):
    # get the working directory absolute path
    working_directory_abs = os.path.abspath(working_directory)
    # joining the directory with the abs pth of the working directory
    directory_full_path = os.path.join(working_directory, directory)
    # get the directory absolute path
    directory_abs_path = os.path.abspath(directory_full_path)
    
    if not directory_abs_path.startswith(working_directory_abs):
        return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
    if not os.path.isdir(directory_abs_path):
        return f'Error: "{directory}" is not a directory'
    
    
    path_content = os.listdir(directory_abs_path)
    content_string = ''
    for file in path_content:
        file_abs_path = os.path.join(directory_abs_path, file)
        file_size = os.path.getsize(file_abs_path)
        content_string += f" - {file} file_size={file_size}, is_dir={os.path.isdir(file_abs_path)}\n"
        
    return content_string
        
schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in the specified directory along with their sizes, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="The directory to list files from, relative to the working directory. If not provided, lists files in the working directory itself.",
            ),
        },
        required=["directory"]
    ),
)