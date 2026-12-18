from functions.run_python_file import run_python_file


def test() -> None:
    result = run_python_file("calculator", "main.py")
    print("Result for 'calculator.py file:")
    print(result)

    result = run_python_file("calculator", "main.py", ["3 + 5"])
    print("Result for 'calculator.py' file with args:")
    print(result)

    result = run_python_file("calculator", "tests.py")
    print("Result for 'tests.py' file':")
    print(result)

    result = run_python_file("calculator", "../main.py")
    print("Result for '../main.py' file':")
    print(result)

    result = run_python_file("calculator", "nonexistent.py")
    print("Result for 'nonexistent.py' file':")
    print(result)

    result = run_python_file("calculator", "lorem.txt")
    print("Result for 'lorem.txt' file':")
    print(result)


if __name__ == "__main__":
    test()
