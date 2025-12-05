import os
from google.genai import types


def write_file(working_directory, file_path, content):
    # get the working directory absolute path
    working_directory_abs = os.path.abspath(working_directory)
    # join the directory with the file path
    file_full_path = os.path.join(working_directory, file_path)
    # get absolute path of the file
    file_abs_path = os.path.abspath(file_full_path)

    # prevent path escape
    if not file_abs_path.startswith(working_directory_abs):
        return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'

    # ensure directory exists
    dir_name = os.path.dirname(file_abs_path)

    if not os.path.exists(dir_name):
        try:
            os.makedirs(dir_name)
        except:
            return f'Error: File not created: "{file_path}"'

    # write file
    try:
        with open(file_abs_path, "w", encoding='utf-8') as f:
            f.write(content)
    except:
        return f'Error: Could not write to "{file_path}"'

    return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'

schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description=(
        "Writes the provided content to a file located within the permitted working "
        "directory. If necessary, intermediate directories are created automatically. "
        "If the file path is outside the working directory, or if the file cannot be "
        "created or written to, an appropriate error message is returned. On success, "
        "the function returns a message indicating the number of characters written."
    ),
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description=(
                    "The path of the file to write to, relative to the working directory. "
                    "Parent directories will be created if they do not already exist."
                ),
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description=(
                    "The text content to write into the file. Existing file contents "
                    "will be overwritten."
                ),
            ),
        },
        required=["file_path", "content"]
    ),
)

