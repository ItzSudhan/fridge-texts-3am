"""Writes the one text a fridge sends its owner at 3am to $MAKEFUN_OUTPUT_DIR/entry.txt."""
import os

TEXT = "You stood in front of me for four minutes and left with one olive. I need you to talk to someone."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    assert 1 <= len(TEXT) <= 160
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
