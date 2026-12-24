import os

LINE = (
    "Toast soft bun; sear 45g beef patty 90s a side, salt+pepper, "
    "melt American cheese over it, add ketchup, mustard, diced onion, "
    "two pickle chips; wrap to steam."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
