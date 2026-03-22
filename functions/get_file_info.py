from os import path 
from pathlib import Path as PathObj

def get_file_info(working_dir, dir="."):
    try:
        target = path.normpath( path.join(working_dir, dir) )

        abs_working = path.abspath(working_dir)
        abs_target = path.normpath( path.join(abs_working, dir) )

        common = path.commonpath([abs_working, abs_target])
        is_common = abs_working == common

        print(f"abs_target: {abs_target}")

        if not is_common:
            return f'Error: Cannot list "{dir}" as it is outside '\
                    'the permitted working directory'

        if not path.isdir(abs_target):
            return f'Error: "{dir}" is not a directory'

        dir_info = []

        for item in PathObj(target).iterdir():
            info = item.info
            stats = item.stat()
            dir_info.append(f"- {item}: file_size={stats.st_size} bytes, "
                            f"is_dir={info.is_dir()}")
            
        return "\n".join(dir_info)
    except Exception as e:
        return f"Error: {e}"