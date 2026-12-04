"""Write the cat's one-star review to <output dir>/entry.txt.

Task: the make.fun contest asks for one piece of text — the funniest one-star
review a house cat could write about its owner's work-from-home setup — saved
as a single UTF-8 line of 1-130 characters in <output dir>/entry.txt, where
the directory comes from MAKEFUN_OUTPUT_DIR (default /output).

Why the line is written the way it is (see NOTES.md for the full reasoning):
- "One star." opens with the verdict, so the joke is legible instantly.
- The complaint is about mealtime (seven o'clock breakfast, now nine), the one
  thing only a cat would time a review by, not a generic list of office gripes.
- "three coffees and two stand-ups" vs. "I have had promises" is the single
  comedic idea: the owner is richly fed and celebrated, the cat got words. The
  closing lands because it is deadpan and short.
- The whole line is 118 characters, leaving headroom under the 130 limit.
"""
import os

# The review, exactly as judged in NOTES.md. Keep terse: every word is a punch line.
LINE = "One star. Breakfast was due at seven. It is now nine. He has had three coffees and two stand-ups. I have had promises."


def write_entry():
    """Create the output directory if needed, write the line as one newline-
    terminated UTF-8 line to entry.txt, and echo it to stdout."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    write_entry()
