from os import makedirs

PARTS = [
    "Autocorrect ($OOPS): ",
    "Kevin typed 'buy the dip' and bought 4,312 tubs of guacamole, ",
    "so the coin now auto-corrects every trade into snacks.",
]
TEXT = "".join(PARTS)
OUT = "/output/entry.txt"


def run():
    assert TEXT == "Autocorrect ($OOPS): Kevin typed 'buy the dip' and bought 4,312 tubs of guacamole, so the coin now auto-corrects every trade into snacks."
    assert 1 <= len(TEXT) <= 160
    makedirs("/output", exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as handle:
        handle.write(TEXT)
    print(TEXT)


if __name__ == "__main__":
    run()
