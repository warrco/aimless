import os
from config import MAX_CHARS
from google.genai import types

def get_file_content(working_directory, file_path):
    absolute_working = os.path.abspath(working_directory)
    absolute_target = os.path.abspath(os.path.join(working_directory, file_path))
    if os.path.commonpath([absolute_working, absolute_target]) != absolute_working:
        return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
    if not os.path.isfile(absolute_target):
        return f'Error: File not found or is not a regular file: "{file_path}"'
    try:
        with open(absolute_target, "r") as f:
            content = f.read(MAX_CHARS)
            if os.path.getsize(absolute_target) > MAX_CHARS:
                content += (
                    f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'
                )
        return content
    except Exception as e:
        return f'Error: {e}'
    
schema_get_files_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Read file contents according to a file path and return their contents up to a limit of 10000 characters.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The file path to read contents from (relative to the predentinfed working directory).",
            ),
        },
        required=["file_path"]
    ),
)