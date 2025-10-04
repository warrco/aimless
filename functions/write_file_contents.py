import os
from google.genai import types

def write_file(working_directory, file_path, content):
    absolute_working = os.path.abspath(working_directory)
    absolute_target = os.path.abspath(os.path.join(working_directory, file_path))

    if os.path.commonpath([absolute_working, absolute_target]) != absolute_working:
        return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
    
    try:
        if not os.path.exists(absolute_target):
            directory_name = os.path.dirname(absolute_target)
            os.makedirs(directory_name, exist_ok=True)
        if os.path.exists(absolute_target) and os.path.isdir(absolute_target):
            return f'Error: "{file_path}" is a directory, not a file'
        with open(absolute_target, "w") as f:
            f.write(content)
        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
    except Exception as e:
        return f'Error: {e}'

schema_write_file_contents = types.FunctionDeclaration(
    name="write_file",
    description="Writes contents to a specific file path. If the file path does not exist, creates it within the bounds of the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to the file to write to, relative to the working directory. If the file does not exist, it will be created.",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="Text content to write to the target file.",
            ),
        },
        required=["file_path", "content"]
    ),
)