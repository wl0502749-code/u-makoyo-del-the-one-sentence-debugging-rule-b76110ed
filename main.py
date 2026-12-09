import os

ENTRY = (
    "When it won't reproduce, stop reading code and diff the passing and "
    "failing runs—input, versions, env, timing, leftover state—until one "
    "difference switches the bug on and off."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
