import os

def write_file(working_directory, file_path, content):
    try:
        working_dir_abs = os.path.abspath(working_directory)
        target_file = os.path.normpath(os.path.join(working_dir_abs, file_path))

        # sprawdzenie, że plik mieści się w katalogu roboczym
        if os.path.commonpath([working_dir_abs, target_file]) != working_dir_abs:
            return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'

        # jeśli istnieje i jest katalogiem → nie można nadpisać
        if os.path.exists(target_file) and os.path.isdir(target_file):
            return f'Error: Cannot write to "{file_path}" as it is a directory'
        
         # utworzenie brakujących katalogów
        parent_dir = os.path.dirname(target_file)
        os.makedirs(parent_dir, exist_ok=True)

        with open(target_file, "w") as f:
            f.write(content)

        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'

    except Exception as e:
        return f"Error: {str(e)}"