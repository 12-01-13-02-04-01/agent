import os
from os import path
from google.genai import types

schema_get_files_info = types.FunctionDeclaration(
    name="write_file",
    description="Write to a new file",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="File path to file to be written to",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="Content to be written to file",
            ),
        },
    ),
)

def write_file(working_directory, file_path, content):
    try:
        abs_working = path.abspath(working_directory)
        abs_target = path.normpath( path.join(abs_working, file_path) )

        common = path.commonpath([abs_working, abs_target])
        is_common = abs_working == common

        target_dir = abs_target.strip(path.basename(abs_target))

        if not is_common:
            return f'Error: Cannot write to "{file_path}" as it is '\
                   f'outside the permitted working directory'

        if path.isdir(abs_target):
            return f'Error: Cannot write to "{file_path}" as it is a directory'

        os.makedirs(target_dir, exist_ok=True)

        with open(abs_target, 'w') as file:
            file.write(content)
            return f'Successfully wrote to "{file_path}" '\
                   f'({len(content)} characters written)'

    except Exception as e:
        return f"Error: {e}"