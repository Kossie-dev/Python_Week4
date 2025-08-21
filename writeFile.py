# First, let's define the content we want to write to the file.
def process_files():
    input_filename=input("Please enter the name of the input file document: ")
    if input_filename != 'input.txt':
        print(f"Error: The file '{input_filename}' is not valid.")
        print("Please check the filename and try again.")
        return
    try:

        with open('input.txt', 'r') as file:
            content=file.read()
            print(f"\nSuccessfully read the content from '{'input.txt'}'.")

        words=content.split()
        word_count=len(words)

        processed_content=content.upper()

        with open('output.txt', 'w') as file:
            file.write(f"Word Count: {word_count}\n\n")
            file.write("--- Procesed Content ---\n")
            file.write(processed_content)

        print(f"Success! The processed content has been written to '{'output.txt'}'.")
        print(f"Total words found: {word_count}")

    except FileNotFoundError:
        print(f"Error: The required file was not found. Please ensure '{'input.txt'}' exists.")
    except Exception as e:
        # This will catch any unexpected errors and print them.
        print(f"An error occurred: {e}")

if __name__== "__main__":
    process_files()