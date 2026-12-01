import os

schema_get_files_info = {
    "type": "function",
    "function": {
        "name": "get_files_info",
        "description": "Lists files in a specified directory relative to the working directory, providing file size and directory status",
        "parameters": {
            "type": "object",
            "properties": {
                "directory": {
                    "type": "string",
                    "description": "Directory path to list files from, relative to the working directory (default is the working directory itself)",
                },
            },
        },
    },
}

def get_files_info(working_directory: str, directory: str = ".") -> str:
    try:
        working_dir_abs = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(working_dir_abs, directory))
        valid_target_dir = os.path.commonpath([working_dir_abs, target_dir])
        if valid_target_dir != working_dir_abs:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
        if os.path.isdir(target_dir) is False:
            return f'Error: "{directory}" is not a directory'
        f'Success: "{directory}" is within the working directory'
        names = os.listdir(target_dir)
        string_list = []
        for name in names:
            name_path_join = os.path.join(target_dir, name)
            file_size = os.path.getsize(name_path_join)
            is_dir = os.path.isdir(name_path_join)
            string_list.append(f"- {name}: file_size={file_size} bytes, is_dir={is_dir}")
        return "\n".join(string_list)
    except Exception as e:
        return f"Error: {e}"
