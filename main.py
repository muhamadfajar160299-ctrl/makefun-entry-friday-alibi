"""The Friday Afternoon Alibi — entry program.

The alibi is a single line in entry.txt, stored in the same directory
as this script. This program delivers that line, byte for byte, to
entry.txt inside the output directory.
"""

import os


def deliver():
    script_folder = os.path.dirname(os.path.abspath(__file__))
    entry_path = os.path.join(script_folder, "entry.txt")

    with open(entry_path, "rb") as reader:
        text = reader.read()

    if not text.strip():
        raise SystemExit("entry.txt is blank; refusing to file an empty alibi")

    output_folder = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not output_folder:
        output_folder = "/output"
    os.makedirs(output_folder, exist_ok=True)

    output_path = os.path.join(output_folder, "entry.txt")
    with open(output_path, "wb") as writer:
        writer.write(text)
    os.chmod(output_path, 0o644)


if __name__ == "__main__":
    deliver()
