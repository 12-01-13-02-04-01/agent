from os import path

def run_python_file(working_directory, file_path, args=None):
    try:
        abs_working = path.abspath(working_directory)
        abs_target = path.normpath( path.join(abs_working, file_path) )

        common = path.commonpath([abs_working, abs_target])
        is_common = abs_working == common

        if not is_common:
            return f'Error: Cannot list "{file_path}" as it is outside '\
                    'the permitted working directory'

        if not path.isfile(abs_target):
            return f'Error: "{file_path}" does not exist '\
                   f'or is not a regular file'
        
        if not path.splitext(abs_target) == '.py':
            return f'Error: "{file_path}" is not a Python file'
        
        command = ["python", abs_target]

        if args:
            command.extend(args)

        

    except Exception as e:
        return f"Error: {e}"