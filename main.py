import os

ENTRY = "2 stars: leaves at 9 to earn my food money, returns too tired for lap duty. Warm laundry remains more reliable. Monitoring."


def main():
    text = ENTRY + "\n"
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(text)
    except OSError:
        with open("./entry.txt", "w", encoding="utf-8") as f:
            f.write(text)
    print(ENTRY)


if __name__ == "__main__":
    main()
