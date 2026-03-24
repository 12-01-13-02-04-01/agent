from functions import files

def main():
    working_dir = "calculator"
    test_files = ["lorem.txt", "main.py", 
                 "pkg/calculator.py", "/bin/cat", 
                 "pkg/does_not_exist.py"]
    
    print("\n\n")

    for file in test_files:
        result = files.get_file_content(working_dir, file)
        print(f"Results for '{file}' content\n"
          f"{result}\n")

if __name__ == "__main__":
    main()