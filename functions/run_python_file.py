import os
import subprocess
from google.genai import types

def run_python_file(working_directory, file_path, args=None):
    try:
        # Budujemy absolutną ścieżkę do pliku
        working_dir_abs = os.path.abspath(working_directory)
        absolute_file_path = os.path.normpath(os.path.join(working_dir_abs, file_path))

        # Sprawdzamy, czy plik znajduje się w dozwolonym katalogu
        if os.path.commonpath([working_dir_abs, absolute_file_path]) != working_dir_abs:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

        # Sprawdzamy, czy plik istnieje i czy jest plikiem Pythona
        if not os.path.isfile(absolute_file_path):
            return f'Error: "{file_path}" does not exist or is not a regular file'
        if not absolute_file_path.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file'
        
        command = ["python", absolute_file_path]
        if args:
            command.extend(args)

        # Uruchamiamy proces
        result = subprocess.run(
            command,
            cwd=working_dir_abs,      # katalog roboczy
            capture_output=True,      # przechwytywanie stdout i stderr
            text=True,                # zwracamy jako stringi
            timeout=30                # limit czasu 30 sekund
        )

        # Tworzymy sformatowany wynik
        output_lines = []
        if result.returncode != 0:
            output_lines.append(f"Process exited with code {result.returncode}")

        if not result.stdout.strip() and not result.stderr.strip():
            output_lines.append("No output produced")
        else:
            if result.stdout.strip():
                output_lines.append(f"STDOUT:\n{result.stdout}")
            if result.stderr.strip():
                output_lines.append(f"STDERR:\n{result.stderr}")

        return "\n".join(output_lines)

    except Exception as e:
        return f"Error: executing Python file: {e}"

# Deklaracja funkcji dla LLM 
schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Executes a Python file relative to the working directory with optional command-line arguments. Returns stdout/stderr output or an error message if execution fails.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to the Python file to execute, relative to the working directory",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(type=types.Type.STRING),
                description="Optional list of command-line arguments to pass to the Python file",
            ),
        },
    ),
)