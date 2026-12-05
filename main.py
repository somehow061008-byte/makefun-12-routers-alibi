# Writes the confirmed entry text to /output/entry.txt
import os

ENTRY = "I didn't drop your call — I was buffering the silence so the Wi-Fi could hear itself think. You're welcome."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
