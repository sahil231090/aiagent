import os
from google.genai import types

def write_file(working_directory, file_path, content):
    try:
        working_dir_abs = os.path.abspath(working_directory)
        file_full_path = os.path.normpath(os.path.join(working_dir_abs, file_path))
        valid_target_dir = os.path.commonpath([working_dir_abs, file_full_path]) == working_dir_abs
        if not valid_target_dir:
            return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
    
        if os.path.isdir(file_full_path):
            return f'Error: Cannot write to "{file_path}" as it is a directory'
        
        dir_full_path = os.path.dirname(file_full_path)
        if not os.path.isdir(dir_full_path):
            os.makedirs(dir_full_path,  exist_ok=True)
            

        with open(file_full_path, "w") as f:
            f.write(content)
        
        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
    except Exception as e:
        return f'Error: {e}'

schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Write the contents into a given file in a specified directory relative to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="the path to write the file content to, relative to the working directory",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="The text string to write to the file",
            ),
        },
        required=['file_path', 'content'],
    ),
)