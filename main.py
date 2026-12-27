import os

ENTRY = (
    "Hey. Your mug. The spoon has been sitting in me for three hours "
    "like a tenant who won't pay rent. Coffee?"
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
