import os

kitchen_confession = (
    "I bought a plant to brighten my kitchen, and now I apologize to it "
    "every time I order takeout in front of it."
)


def deliver_punchline():
    if not 90 <= len(kitchen_confession) <= 140:
        raise ValueError("one-liner must stay within 90-140 characters")
    if kitchen_confession.count(".") != 1 or "plant" not in kitchen_confession:
        raise ValueError("expected a single sentence about the plant")
    if kitchen_confession.index("apologize") > kitchen_confession.index("takeout"):
        raise ValueError("the apology must land before the takeout reveal")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as sink:
        sink.write(kitchen_confession)
    print(len(kitchen_confession))


if __name__ == "__main__":
    deliver_punchline()
