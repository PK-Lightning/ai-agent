import get_files_info
import os

def main():
    working_directory = 'calculator'
    directory = '../'
    test_path = os.path.join(working_directory, directory)
    abs_from_test = os.path.abspath(test_path)
    abs_actual = os.path.abspath(directory)
    print(f'test_path: {test_path}')
    print(f'abs_test_path: {abs_from_test}')
    print(f'abs actual: {abs_actual}')
    return
if __name__ == "__main__":
    main()