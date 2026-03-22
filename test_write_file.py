from functions import write_file as wf

def main():
    working_dir = "calculator"
    test_paths = ["lorem.txt", 
                  "pkg/morelorem.txt",
                  "/tmp/temp.txt"]
    test_content = ["wait, this isn't lorem ipsum",
                    "lorem ipsum dolor sit amet",
                    "this should not be allowed"]
    
    for i, path in enumerate(test_paths):
        result = wf.write_file(working_dir, path, test_content[i])
        print(f"Results for writing file '{path}'\n"
              f"{result}")

if __name__ == "__main__":
    main()