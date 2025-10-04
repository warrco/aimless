import os
import subprocess
import sys
from google.genai import types


def run_python_file(working_directory, file_path, args=None):
    absolute_working = os.path.abspath(working_directory)
    absolute_target = os.path.abspath(os.path.join(working_directory, file_path))

    if os.path.commonpath([absolute_working, absolute_target]) != absolute_working:
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
    
    if not os.path.isfile(absolute_target):
        return f'Error: File "{file_path}" not found.'
    
    _, ext = os.path.splitext(file_path)
    if ext.lower() != ".py":
        return f'Error: "{file_path}" is not a Python file.'
    
    try:
        commands = [sys.executable, absolute_target]
        if args:
            commands.extend(args)

        completed_process = subprocess.run(
            commands,
            capture_output=True,
            timeout=30,
            text=True,
            cwd=absolute_working,
        )

        output = []
        if completed_process.stdout:
            output.append(f'STDOUT:\n{completed_process.stdout}')

        if completed_process.stderr:
            output.append(f'STDERR:\n{completed_process.stderr}')

        if completed_process.returncode != 0:
            output.append(f'Process exited with code {completed_process.returncode}')

        return "\n".join(output) if output else "No output produced."
    except Exception as e:
        return f'Error: executing Python file: {e}'
    

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Execute a Python file inside the predefined working directory with optional arguments, returning stdout, stderr, and exit code info.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to the Python file (relative to the predefined working directory). Must end with .py.",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                description="Optional list of command-line arguments to pass to the Python file.",
                items=types.Schema(type=types.Type.STRING)
            )
        },
        required=["file_path"]
    ),
)