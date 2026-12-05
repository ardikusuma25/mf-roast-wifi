# One Line, No Mercy: Roast Your Wi-Fi (make.fun)
# Gate: /output/entry.txt is UTF-8 text of 1 to 180 characters.
# One line roasting my Wi-Fi, no mercy; judged on funniness.
# Draft basis: a concrete, universal scene - full bars where it
# does not matter, dead air the second a work call needs it.

import os

ENTRY = 'My Wi-Fi has five bars and zero courage: full signal in the bathroom, drops dead the second my boss says "share your screen".'


def write_entry(text, out_dir="/output"):
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


def main():
    write_entry(ENTRY)
    print(f"wrote entry.txt ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
