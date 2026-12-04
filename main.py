"""Write the cat's one-star review to <output dir>/entry.txt."""
import os

LINE = "One star. Breakfast was due at seven. It is now nine. He has had three coffees and two stand-ups. I have had promises."


def write_entry():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    write_entry()
