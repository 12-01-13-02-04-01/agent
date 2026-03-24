import subprocess
from os import path
from google.genai import types

schema_get_files_info = types.FunctionDeclaration(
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
            ),
        },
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