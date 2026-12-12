import os

LINE = (
    "Sorry I dropped you at 2:47 a.m.: Unit 4B's microwave reheated rendang "
    "on my 2.4 GHz channel, and for three minutes I answered to 'rendang'."
)


def main():
    print(LINE)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        pass


if __name__ == "__main__":
    main()
