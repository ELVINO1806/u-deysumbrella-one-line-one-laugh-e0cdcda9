
import os

TEXT = "My bank called to ask if I was okay. I said no, but thanks for finally noticing."


def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    # Write the line exactly as-is: no trailing newline, no extra bytes.
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(TEXT)


if __name__ == "__main__":
    main()
