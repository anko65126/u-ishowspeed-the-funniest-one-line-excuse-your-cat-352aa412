import os

STATEMENT = (
    "I did not knock it over; I ran 14 gravity trials, it failed every single "
    "one, and the table, which watched all 14 in silence, is the only witness "
    "in this house you should be questioning, and frankly it looks nervous."
)


def deliver():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as out:
        out.write(STATEMENT + "\n")


if __name__ == "__main__":
    deliver()
