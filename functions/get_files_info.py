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


def get_dir_details(directory: str) -> list[str]:
    children: list[str] = []
    for child in os.listdir(directory):
        abs_child = os.path.join(directory, child)
        children.append(
            f"  - {child}: file_size={os.path.getsize(abs_child)} bytes, is_dir={os.path.isdir(abs_child)}"
        )
    return children


def get_files_info(working_directory: str, directory: str = ".") -> str:
    try:
        abs_working_dir = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(abs_working_dir, directory))
        if os.path.commonpath([abs_working_dir, target_dir]) != abs_working_dir:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
        if not os.path.isdir(target_dir):
            return f'Error: "{directory}" is not a directory'

        return "\n".join(get_dir_details(target_dir))

    except Exception as e:  # noqa: BLE001
        return f"Error: {e}"
