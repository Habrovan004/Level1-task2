def count_words(filename):
    """
    Reads a text file and counts the number of words in it.

    Args:
        filename (str): Path to the text file.

    Returns:
        int: Number of words in the file.
    """
    try:
        with open(filename, 'r', encoding='utf-8') as file:
            content = file.read()
            words = content.split()
            word_count = len(words)
            print(f"File '{filename}' contains {word_count} word(s).")
            return word_count

    except FileNotFoundError:
        print(f"Error: The file '{filename}' was not found.")
    except PermissionError:
        print(f"Error: Permission denied when trying to read '{filename}'.")
    except UnicodeDecodeError:
        print(f"Error: Could not decode '{filename}'. Make sure it is a valid text file.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")

    return 0


if __name__ == "__main__":
    import sys

    if len(sys.argv) < 2:
        # Default demo if no argument is provided
        import tempfile, os

        sample_text = "The quick brown fox jumps over the lazy dog. Python is great for file handling!"
        with tempfile.NamedTemporaryFile(mode='w', suffix='.txt', delete=False) as tmp:
            tmp.write(sample_text)
            tmp_path = tmp.name

        print("No file provided. Running demo with a temporary file...\n")
        print(f"File content:\n  \"{sample_text}\"\n")
        count_words(tmp_path)
        os.unlink(tmp_path)
    else:
        count_words(sys.argv[1])