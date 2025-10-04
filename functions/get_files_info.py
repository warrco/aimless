import os
from google.genai import types

def get_files_info(working_directory, directory="."):
    absolute_working = os.path.abspath(working_directory)
    absolute_target = os.path.abspath(os.path.join(working_directory, directory))

    try:   
        if os.path.commonpath([absolute_working, absolute_target]) != absolute_working:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
        
        if os.path.isfile(absolute_target):
            return f'Error: "{directory}" is not a directory'
        
        directory_contents = os.listdir(absolute_target)
        results = []
        for file in directory_contents:
            file_name = os.path.join(absolute_target, file)
            results.append(f'- {file}: file_size={os.path.getsize(file_name)} bytes, is_dir={os.path.isdir(file_name)}')
  
        return "\n".join(results)
    
    except Exception as e:
        return f"Error: {e}"
    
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
    ),
)