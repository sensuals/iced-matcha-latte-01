import os

ENTRY = (
    "Sift 3g ceremonial matcha into a bowl, add 60g water at 75°C, and whisk "
    "in a fast W for 20 seconds until smooth, foamy and lump-free. Stir in "
    "10g honey while warm. Fill a glass with 120g ice and 180g cold whole "
    "milk, then pour the matcha slowly over the back of a spoon so it layers "
    "green on top. Stir once. Tip: 1g matcha per 60g milk stays vivid as "
    "the ice melts."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
