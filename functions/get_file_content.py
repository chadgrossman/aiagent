import os

from config import *


def get_file_content(working_directory: str, file_path: str) -> str:
    try:
        abs_working_dir = os.path.abspath(working_directory)
        target_file = os.path.normpath(os.path.join(abs_working_dir, file_path))
        if os.path.commonpath([abs_working_dir, target_file]) != abs_working_dir:
            return f'Error: Cannot list "{file_path}" as it is outside the permitted working file_path'
        if not os.path.isfile(target_file):
            return f'Error: File not found or is not a regular file: "{file_path}"'

        with open(target_file) as file:
            content = file.read(MAX_FILE_CHARS)
            if file.read(1):
                content += (
                    f'[...File "{file_path}" truncated at {MAX_FILE_CHARS} characters]'
                )
            return content

    except Exception as e:  # noqa: BLE001
        return f"Error: {e}"
