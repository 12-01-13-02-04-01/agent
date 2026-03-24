from functions import files

def main():
    working_dir = "calculator"
    test_path = [".", "pkg", "/bin", "../"]
    
    for path in test_path:
        result = files.get_file_info(working_dir, path)
        print(f"Results for '{path}' directory\n"
          f"{result}")

if __name__ == "__main__":
    main()