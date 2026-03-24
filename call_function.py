from google.genai import types
from functions.files import *

available_functions = types.Tool(
    function_declarations=[
        schema_get_files_info
    ]
)

functions_list = [
    schema_get_files_info
]