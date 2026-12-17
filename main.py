import os

# One sentence, 23 words: a modern job in a kitchen-table image
# grandma already knows -- hiding the biscuits.
LINE = "Grandma, I'm a digital-detox coach: adults pay me to hide their phones like you hid biscuits, until they can talk at dinner again."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
