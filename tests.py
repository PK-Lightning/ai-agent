from functions.run_python_file import run_python_file

def main():
    tests = [
        ("calculator", "main.py"),
        # ("calculator", "main.py", ["3 + 5"]),
        # ("calculator", "tests.py"),
        # ("calculator", "../main.py"),
        # ("calculator", "nonexistent.py")
    ]
    for test in tests:
        print(f'Result for {test[1]} file:')
        print(run_python_file(test[0], test[1]))

if __name__ == "__main__":
    main()