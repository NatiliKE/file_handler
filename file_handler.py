def modify_content(content):
    """
    Modify the file content before writing to a new file.
    In this example, we will convert all text to uppercase.
    """
    return content.upper()


def read_and_write_file():
    try:
        # Ask user for input file name
        input_filename = input("Enter the name of the file to read: ").strip()

        # Open and read the file
        with open(input_filename, "r") as infile:
            content = infile.read()

        # Modify content
        modified_content = modify_content(content)

        # Create output file name
        output_filename = "modified_" + input_filename

        # Write modified content to new file
        with open(output_filename, "w") as outfile:
            outfile.write(modified_content)

        print(f"✅ Modified content written successfully to '{output_filename}'.")

    except FileNotFoundError:
        print("❌ Error: The file you entered does not exist.")
    except PermissionError:
        print("❌ Error: You don’t have permission to read this file.")
    except Exception as e:
        print(f"❌ An unexpected error occurred: {e}")


# Run the program
if __name__ == "__main__":
    read_and_write_file()
