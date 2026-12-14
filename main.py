import os

LINE = (
    "I didn't oversleep; I attended a very convincing dream where "
    "I'd already woken up, showered, and left on time."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
