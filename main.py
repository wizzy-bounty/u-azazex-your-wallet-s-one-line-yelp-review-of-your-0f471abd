import os

REVIEW = (
    "\u2605\u2606\u2606\u2606\u2606 Wallet here: he stuffed me on payday, blew $74 on a "
    "2 a.m. air fryer, and pays $19.99/mo for a meditation app he opens "
    "only to calm down about money."
)


def write_entry(text, out_dir):
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


def main():
    write_entry(REVIEW, os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


if __name__ == "__main__":
    main()
