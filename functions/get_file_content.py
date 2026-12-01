import os

from config import MAX_CHARACTERS

schema_get_file_content = {
    "type": "function",
    "function": {
        "name": "get_file_content",
        "description": "Returns file content and a statement string reporting the called file path and how many characters the content is truncated to",
        "parameters": {
            "type": "object",
            "properties": {"file_path":
            {"type": "string", "description": "Path to the specified file"}
            },
        },
    },
}

def get_file_content(working_directory: str, file_path: str) -> str:
    try:
        working_dir_abs = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(working_dir_abs, file_path))
        valid_target_dir = os.path.commonpath([working_dir_abs, target_dir])
        if valid_target_dir != working_dir_abs:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
        if os.path.isfile(target_dir) is False:
            return f'Error: File not found or is not a regular file: "{file_path}"'
        with open(target_dir) as f:
            content_string = f.read(MAX_CHARACTERS)
            if f.read(1):
                content_string += f'[...File "{file_path}" truncated at {MAX_CHARACTERS} characters]'
            return content_string
    except Exception as e:
        return f"Error: {e}"
