from os import makedirs
from os.path import join

ENTRY = "Autocorrect ($OOPS): Kevin typed 'buy the dip' and bought 4,312 tubs of guacamole, so the coin now auto-corrects every trade into snacks."
OUT_DIR = "/output"
OUT_PATH = join(OUT_DIR, "entry.txt")


def main():
    makedirs(OUT_DIR, exist_ok=True)
    with open(OUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
