"""Santa's excuse for the wrong gift (195/200 chars), written deterministically."""
import os

ENTRY = (
    "Ho ho—sorry, Timmy: your bike is under the neighbor's tree because "
    "their chimney had better parking, and my reindeer union bans "
    "double-parking after midnight. Blitzen filed the complaint himself."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
