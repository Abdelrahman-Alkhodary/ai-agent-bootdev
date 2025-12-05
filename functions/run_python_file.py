import os
import subprocess
from google.genai import types


def run_python_file(working_directory, file_path, args=[]):
    # get the working directory absolute path
    working_directory_abs = os.path.abspath(working_directory)
    # joining the directory with the abs pth of the working directory
    file_full_path = os.path.join(working_directory, file_path)
    # get the directory absolute path
    file_abs_path = os.path.abspath(file_full_path)
    
    if not file_abs_path.startswith(working_directory_abs):
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
    if not os.path.exists(file_abs_path):
        return f'Error: File "{file_path}" not found.'
    if not file_path.endswith('.py'):
        return f'Error: "{file_path}" is not a Python file.'
    
    # Build command
    cmd = ["python", file_abs_path] + args
    try:
        completed_process = subprocess.run(
            cmd,
            cwd=working_directory_abs,
            capture_output=True,
            text=True,
            timeout=30
        )
        
        # Build output response
        output_parts = []

        if completed_process.stdout.strip():
            output_parts.append(f"STDOUT:\n{completed_process.stdout}")
        if completed_process.stderr.strip():
            output_parts.append(f"STDERR:\n{completed_process.stderr}")

        # If nothing printed
        if not output_parts:
            output_parts.append("No output produced")

        # Non-zero exit code
        if completed_process.returncode != 0:
            output_parts.append(f"Process exited with code {completed_process.returncode}")

        return "\n".join(output_parts)

    except Exception as e:
        return f"Error: executing Python file: {e}"
    
schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description=(
        "Executes a Python file located within the permitted working directory. "
        "The function runs the file using the system's Python interpreter with an execution "
        "timeout of 30 seconds, captures both stdout and stderr, and returns a formatted "
        "string containing the output. If the file is outside the working directory, not "
        "found, or is not a Python (.py) file, an appropriate error message is returned. "
        "Additional arguments may be passed to the script using the args parameter."
    ),
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description=(
                    "Path to the Python file to execute, relative to the working directory. "
                    "Must refer to an existing .py file within the permitted directory."
                ),
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                description=(
                    "A list of additional arguments to pass to the Python script. "
                    "Each entry is interpreted as a string argument in the command."
                    "If there are no arguments return an empty list"
                ),
                items=types.Schema(type=types.Type.STRING),
            ),
        },
        required=["file_path", "args"]
    ),
)
