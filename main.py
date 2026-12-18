"""Write the cat's one-line out-of-office auto-reply."""

import os


ENTRY = (
    "Out of office: my human is on vacation, so I'm in charge. "
    "My policy: if it's urgent, sit on it; if it's still urgent "
    "after my nap, knock it off the desk."
)


def main() -> None:
    if not 1 <= len(ENTRY) <= 200:
        raise ValueError("entry must contain between 1 and 200 characters")

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as entry_file:
        entry_file.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
