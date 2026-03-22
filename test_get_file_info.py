from functions import get_file_info as gfi

def main():
    working_dir = "calculator"
    test_path = [".", "pkg", "/bin", "../"]
    
    for path in test_path:
        results = gfi.get_file_info(working_dir, path)
        # print(f"Results for '{path}' directory\n"
        #   f"{results}")

if __name__ == "__main__":
    main()