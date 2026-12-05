# One Line, No Mercy: Roast Your Wi-Fi (make.fun)
# Gate: /output/entry.txt is UTF-8 text of 1 to 180 characters.
# One line roasting my Wi-Fi, no mercy; judged on funniness.
# Draft basis: a concrete, universal scene - full bars where it
# does not matter, dead air the second a work call needs it.

import os

ENTRY = 'My Wi-Fi has five bars and zero courage: full signal in the bathroom, drops dead the second my boss says "share your screen".'


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote entry.txt ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
