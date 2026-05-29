#!/usr/bin/env python3
import hashlib
import os

# ANSI escape codes for text styling (Bold + Color)
BOLD_GREEN = "\033[1;92m"
BOLD_RED = "\033[1;91m"
BOLD_CYAN = "\033[1;96m"
RESET = "\033[0m"

def extract_hash(input_string):
    """
    Checks if the input is a path to a checksum file.
    If yes, reads the file and extracts the hash. If no, returns the raw string.
    """
    # Clean the input from quotes and extra spaces
    clean_input = input_string.strip().strip("'\"")

    # Check if it points to an existing file
    if os.path.isfile(clean_input):
        try:
            with open(clean_input, "r", encoding="utf-8", errors="ignore") as f:
                content = f.read().strip()
                # Checksum files usually contain: "hash  filename"
                # We grab the first element (the hash itself)
                if content:
                    return content.split()[0].lower()
        except Exception:
            pass

    # If it's not a file, return it as a regular text hash
    return input_string.strip().lower()

def check_file_hash():
    # Start the infinite interactive loop
    while True:
        print(f"\n{BOLD_CYAN}--- Universal Checksum Calculator ---{RESET}")

        # Get the target file path
        file_path = input("Enter path to the target file: ").strip().strip("'\"")

        # Get the expected hash or a checksum file path
        hash_input = input("Paste the expected hash OR drag-and-drop a .sha256/.md5 file: ")
        correct_hash = extract_hash(hash_input)

        # Automatically detect the hashing algorithm by string length
        hash_len = len(correct_hash)
        if hash_len == 64:
            algo_name = "SHA-256"
            hasher = hashlib.sha256()
        elif hash_len == 32:
            algo_name = "MD5"
            hasher = hashlib.md5()
        elif hash_len == 40:
            algo_name = "SHA-1"
            hasher = hashlib.sha1()
        else:
            algo_name = "SHA-256 (default)"
            hasher = hashlib.sha256()

        print(f"\nDetected algorithm: {BOLD_CYAN}{algo_name}{RESET}")
        print("Processing file, please wait...")

        try:
            # Read the target file in binary chunks to optimize RAM usage
            with open(file_path, "rb") as f:
                for byte_block in iter(lambda: f.read(4096), b""):
                    hasher.update(byte_block)

            calculated_hash = hasher.hexdigest()

            print("-" * 50)
            print(f"Calculated hash: {calculated_hash}")
            print(f"Expected hash:   {correct_hash}")
            print("-" * 50)

            # Print the bold, color-coded Result (Итог)
            if calculated_hash == correct_hash:
                print(f"Result: {BOLD_GREEN}{algo_name} Checksums match perfectly! ✅{RESET}")
            else:
                print(f"Result: {BOLD_RED}{algo_name} Checksums DO NOT match! ❌{RESET}")

        except FileNotFoundError:
            print(f"{BOLD_RED}Error: Target file not found. Check the path. ❌{RESET}")
        except PermissionError:
            print(f"{BOLD_RED}Error: Permission denied to read this file. ❌{RESET}")

        print("-" * 50)

        # Interactive navigation menu
        print("What's next?")
        print("1 — Check another file")
        print("0 — Exit program")

        action = input("\nSelect action (1 or 0): ").strip()

        if action == "0":
            print("\nExiting the calculator. Have a great day! 👋")
            break  # Break the loop and safely close the script
        elif action == "1":
            print("\nMoving to the next file...")
        else:
            print("\nUnknown command. Returning to the beginning...")

if __name__ == "__main__":
    check_file_hash()
