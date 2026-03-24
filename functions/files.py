import os
import subprocess
from os import path 
from google.genai import types
from pathlib import Path as PathObj

MAX_CHARACTERS = 10_000


schema_write_file = types.FunctionDeclaration(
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
            )
        }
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


schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Execute python file in subprocess",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="File path to python file for executing",
            ),
            "args": types.Schema(
                type=types.Type.STRING,
                description="Additional arguments for python file",
            )
        }
    ),
)

def run_python_file(working_directory, file_path, args=None):
    try:
        abs_working = path.abspath(working_directory)
        abs_target = path.normpath( path.join(abs_working, file_path) )

        common = path.commonpath([abs_working, abs_target])
        is_common = abs_working == common

        if not is_common:
            return f'Error: Cannot execute "{file_path}" as it is outside '\
                    'the permitted working directory'

        if not path.isfile(abs_target):
            return f'Error: "{file_path}" does not exist '\
                   f'or is not a regular file'
        
        if not path.splitext(abs_target)[1] == '.py':
            return f'Error: "{file_path}" is not a Python file'
        
        command = ["python", abs_target]

        if args:
            command.extend(args)

        sub_py = subprocess.run(
                                command, 
                                text=True,
                                timeout=30,
                                cwd=abs_working,
                                capture_output=True,
                               )
        
        result_parts = []

        if sub_py.returncode != 0:
            result_parts.append(f'Process exited with code {sub_py.returncode}')

        if sub_py.stderr or sub_py.stdout:
            err = sub_py.stderr if sub_py.stderr else ""
            out = sub_py.stdout if sub_py.stdout else ""

            result_parts.append(f'STDERR: {err}')
            result_parts.append(f'STDOUT: {out}')
        
        return '\n'.join(result_parts)

    except Exception as e:
        return f"Error: executing Python file: {e}"


schema_get_file_content = types.FunctionDeclaration(
    name="get_files_content",
    description="Scan the first 10,000 characters of a file. truncating characters past max",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="File path to file for scanning",
            )
        }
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
            contents = file.read(MAX_CHARACTERS)
            
            if file.read(1):
                contents += f'\t[...File "{target}" truncated '\
                            f'at {MAX_CHARACTERS} characters]'
                
        return contents
            
    except Exception as e:
        return f"Error: {e}"


schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in a specified directory relative to the working directory, providing file size and directory status",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="Directory path to list files from, relative to the working directory (default is the working directory itself)",
            )
        }
    )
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
    

if __name__ == "__main__":
    props = dict(
        arg0=types.Schema(
            type=types.Type.STRING,
            description="Arg0",
        ),
        arg1=types.Schema(
            type=types.Type.STRING,
            description="Arg1",
        )
    )

    schema = types.FunctionDeclaration(
        name="Function Declaration",
        description="Function Description",
        parameters=types.Schema(
            type=types.Type.OBJECT,
            properties=props
        )
    )