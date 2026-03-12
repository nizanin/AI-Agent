from functions.get_file_content import get_file_content

def main():
    # Test 1: Lorem ipsum - powinno być 10000 znaków + komunikat o truncation
    lorem_result = get_file_content("calculator", "lorem.txt")
    print("Test 1: lorem.txt")
    print(f"Length of content: {len(lorem_result)}")
    print("Ends with truncation message?" , lorem_result.endswith('[...File "lorem.txt" truncated at 10000 characters]'))
    print()

    # Test 2: Normal small file - main.py
    main_result = get_file_content("calculator", "main.py")
    print("Test 2: main.py")
    print(main_result)
    print()

    # Test 3: Nested file - pkg/calculator.py
    pkg_result = get_file_content("calculator", "pkg/calculator.py")
    print("Test 3: pkg/calculator.py")
    print(pkg_result)
    print()

    # Test 4: File outside working directory - /bin/cat
    outside_result = get_file_content("calculator", "/bin/cat")
    print("Test 4: /bin/cat")
    print(outside_result)
    print()

    # Test 5: Non-existent file - pkg/does_not_exist.py
    nonexistent_result = get_file_content("calculator", "pkg/does_not_exist.py")
    print("Test 5: pkg/does_not_exist.py")
    print(nonexistent_result)
    print()


if __name__ == "__main__":
    main()