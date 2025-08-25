def modify_content(content):
    # Example modification: add line numbers and convert to uppercase
    modified = []
    for i, line in enumerate(content, start=1):
        modified.append(f"{i}: {line.strip().upper()}")
    return modified

def main():
    filename = input("📂 Enter the filename to read: ")

    try:
        with open(filename, 'r') as file:
            original_content = file.readlines()
            print("✅ File read successfully.")

        modified_content = modify_content(original_content)
        new_filename = f"modified_{filename}"

        with open(new_filename, 'w') as new_file:
            for line in modified_content:
                new_file.write(line + '\n')

        print(f"✅ Modified content written to: {new_filename}")

    except FileNotFoundError:
        print(f"❌ Error: The file '{filename}' was not found. Please check the name and try again.")
    except PermissionError:
        print(f"❌ Error: You don't have permission to read '{filename}'.")
    except Exception as e:
        print(f"⚠️ Unexpected error: {e}")
    finally:
        print("📌 Program finished.")

if __name__ == "__main__":
    main()