# First, let's define the content we want to write to the file.
def process_files():
    try:
        content_to_write = (
            "Hello, let's get into the world of File Handling in Python.\n"
            "File Handling in Python is the ability to perform various operations on files, "
            "like reading from and writing to them.\n"
            "Files are used to store data permanently (like text documents, images, or spreadsheets).\n"
            "Unlike variables, which lose their values when a program ends, files provide persistent storage.\n"
            "File handling in Python allows you to: Open files in different modes, read and write data "
            "in a variety of formats, and close files to free up system resources."
        )

        with open('input.txt', 'w') as file:
            # The .write() method is what actually puts the content into the file.
            file.write(content_to_write)
        
        print("Success! The content has been written to input.txt.")
        
        with open('input.txt', 'r') as file:
            content=file.read()

        words=content.split()
        word_count=len(words)

        processed_content=content.upper()

        with open('output.txt', 'w') as file:
            file.write(f"Word Count: {word_count}\n\n")
            file.write("--- Procesed Content ---\n")
            file.write(processed_content)

        print(f"Success! The file '{'output.txt'}' has been created with the processed data.")
        print(f"Total words found: {word_count}")

    except FileNotFoundError:
        print(f"Error: A required file was not found. Please ensure '{'input.txt'}' exists.")
    except Exception as e:
        # This will catch any unexpected errors and print them.
        print(f"An error occurred: {e}")

if __name__== "__main__":
    process_files()