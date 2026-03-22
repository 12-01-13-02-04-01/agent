from functions import get_file_info as gfi

def main():
    working_dir = "calculator"
    test_path = [".", "pkg", "/bin", "../"]
    
    for path in test_path:
        result = gfi.get_file_info(working_dir, path)
        print(f"Results for '{path}' directory\n"
          f"{result}")

if __name__ == "__main__":
    main()