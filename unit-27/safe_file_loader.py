def read_file(filename):
    try:
        with open(filename, "r") as file:
            content = file.read()
    except FileNotFoundError:
        print(f"Error: The file '{filename}' was not found.")

    else:
        print("File opened successfully!")
        print("File content;")
        print(content)

#Test with an existing file
read_file("creche_list.txt")

#Test with a non-existing file
read_file("sample.txt")
