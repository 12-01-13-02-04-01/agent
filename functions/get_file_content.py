from os import path
from google.genai import types
from config import FileConfig as FC

schema_get_files_info = types.FunctionDeclaration(
    name="get_files_content",
    description="Scan the first 10,000 characters of a file. truncating characters past max",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="File path to file for scanning",
            ),
        },
    ),
)

def get_file_content(working_directory, file_path):
    try:
        target = path.normpath( path.join(working_directory, file_path) )

        abs_working = path.abspath(working_directory)
        abs_target = path.normpath( path.join(abs_working, file_path) )

        common = path.commonpath([abs_working, abs_target])
        is_common = abs_working == common

        if not is_common:
            return f'Error: Cannot read "{target}" as it is ' \
                    'outside the permitted working directory'

        if not path.isfile(abs_target):
            return f'Error: File not found or '\
                   f'is not a regular file: "{target}"'

        with open(abs_target) as file:
            contents = file.read(FC.MAX_READ_CHARS)
            
            if file.read(1):
                contents += f'\t[...File "{target}" truncated '\
                            f'at {FC.MAX_READ_CHARS} characters]'
                
        return contents
            
    except Exception as e:
        return f"Error: {e}"