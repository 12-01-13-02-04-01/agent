from functions import files

def main():
    working_dir = 'calculator'
    
    result = files.run_python_file(working_dir, 'main.py')
    print(f'Results for running "main.py"\n{result}\n')

    result = files.run_python_file(working_dir, 'main.py', '3 + 5')
    print(f'Results for running "main.py"\n{result}\n')

    result = files.run_python_file(working_dir, 'tests.py')
    print(f'Results for running "tests.py"\n{result}\n')

    result = files.run_python_file(working_dir, '../main.py')
    print(f'Results for running "../main.py"\n{result}\n')

    result = files.run_python_file(working_dir, 'nonexistent.py')
    print(f'Results for running "nonexistent.py"\n{result}\n')

    result = files.run_python_file(working_dir, 'lorem.txt')
    print(f'Results for running "lorem.txt"\n{result}\n')


if __name__ == '__main__':
    main()