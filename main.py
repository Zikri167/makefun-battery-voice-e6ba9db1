import os

TEXT = "At 3%, I watched you photograph the whiteboard, nod wisely, and never open that photo again."


def main():
    if not 1 <= len(TEXT) <= 200:
        raise ValueError("entry must be 1-200 characters")
    if len(TEXT.split()) > 25:
        raise ValueError("entry must be 25 words or fewer")
    if not TEXT.strip() or TEXT != TEXT.strip():
        raise ValueError("entry must not be blank or padded")
    if sum(TEXT.count(mark) for mark in ".!?") != 1:
        raise ValueError("entry must be a single sentence")
    output_path = os.environ.get("ENTRY_OUTPUT_PATH", "/output/entry.txt")
    parent = os.path.dirname(os.path.abspath(output_path))
    os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(TEXT)


if __name__ == "__main__":
    main()
