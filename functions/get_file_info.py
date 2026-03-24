from os import path 
from google.genai import types
from pathlib import Path as PathObj

schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in a specified directory relative to the working directory, providing file size and directory status",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="Directory path to list files from, relative to the working directory (default is the working directory itself)",
            ),
        },
    ),
)

def get_file_info(working_dir, dir="."):
    try:
        abs_working = path.abspath(working_dir)
        abs_target = path.normpath( path.join(abs_working, dir) )

        common = path.commonpath([abs_working, abs_target])
        is_common = abs_working == common

        if not is_common:
            return f'Error: Cannot list "{dir}" as it is outside '\
                    'the permitted working directory'

        if not path.isdir(abs_target):
            return f'Error: "{dir}" is not a directory'

        dir_info = []

        for item in PathObj(abs_target).iterdir():
            short_path = item.relative_to(abs_working)
            info = item.info
            stats = item.stat()
            dir_info.append(f"- {short_path}: file_size={stats.st_size} bytes, "
                            f"is_dir={info.is_dir()}")
            
        return "\n".join(dir_info)
    except Exception as e:
        return f"Error: {e}"