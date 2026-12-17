import os

# The excuse: noble self-sacrifice, framed as a Christmas gift.
LINE = (
    "I ate the last cookie so nobody else would feel guilty; "
    "taking the blame is my Christmas gift to this family."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
