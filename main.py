import os

LINE = "Motion carried: we're doing the thing nobody hates, at the place with parking, "
LINE += "and anyone replying after this is volunteering to organize it."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
