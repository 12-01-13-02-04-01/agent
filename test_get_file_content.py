from functions import get_file_content as gfc

def main():
    working_dir = "calculator"
    test_path = ["lorem.txt", ".", "pkg", "/bin", "../"]
    
    for path in test_path:
        results = gfc.get_file_content(working_dir, path)
        print(f"Results for '{path}' directory\n"
          f"{results}")

if __name__ == "__main__":
    main()