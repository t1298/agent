import os, sys, argparse, subprocess

schema_run_python_file = {
    "type": "function",
    "function": {
        "name": "run_python_file",
        "description": "Executes python (.py) files (this function should be preferentially called if a prompt asks for a python file to be run)",
        "parameters": {
            "type": "object",
            "properties": {
                "directory": {
                    "type": "string",
                    "description": "Directory path to list files from, relative to the working directory (default is the working directory itself)",
                }, "file_path": {"type": "string", "description": "Path to the specified file"
                }, "args": {"type": "array of strings", "description": "Optional arguments that may be passed into the python file"}
            },
        },
    },
}

def run_python_file(working_directory: str, file_path: str, args: list[str] | None = None) -> str:
    try:
        working_dir_abs = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(working_dir_abs, file_path))
        valid_target_dir = os.path.commonpath([working_dir_abs, target_dir])
        absolute_file_path = os.path.abspath(target_dir)
        if valid_target_dir != working_dir_abs:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        if os.path.isfile(target_dir) is False:
            return f'Error: "{file_path}" does not exist or is not a regular file'
        if file_path.endswith(".py") == False:
            return f'Error: "{file_path}" is not a Python file'
        command = ["python", absolute_file_path]
        if args != None:
            command.extend(args)
        completed_process = subprocess.run(command, capture_output=True, text=True, timeout=30)
        output_string = ""
        if completed_process.returncode != 0:
            output_string += f"Process exited with code {completed_process.returncode}"
        if completed_process.stdout == None and completed_process.stderr == None:
            output_string += f"Process exited with code {completed_process.returncode}"
        else:
            output_string += f"\nSTDOUT: {completed_process.stdout}\nSTDERR: {completed_process.stderr}"
        return output_string
    except Exception as e:
        return f"Error: executing Python file: {e}"
