from functions.run_python_file import run_python_file

def main():
    print("Test 1: Uruchomienie main.py bez argumentów")
    result = run_python_file("calculator", "main.py")
    print(result)
    print("-" * 50)

    print("Test 2: Uruchomienie main.py z argumentem '3 + 5'")
    result = run_python_file("calculator", "main.py", ["3 + 5"])
    print(result)
    print("-" * 50)

    print("Test 3: Uruchomienie tests.py")
    result = run_python_file("calculator", "tests.py")
    print(result)
    print("-" * 50)

    print("Test 4: Próba uruchomienia pliku poza katalogiem roboczym")
    result = run_python_file("calculator", "../main.py")
    print(result)
    print("-" * 50)

    print("Test 5: Próba uruchomienia nieistniejącego pliku")
    result = run_python_file("calculator", "nonexistent.py")
    print(result)
    print("-" * 50)

    print("Test 6: Próba uruchomienia pliku, który nie jest Pythonem")
    result = run_python_file("calculator", "lorem.txt")
    print(result)
    print("-" * 50)

if __name__ == "__main__":
    main()