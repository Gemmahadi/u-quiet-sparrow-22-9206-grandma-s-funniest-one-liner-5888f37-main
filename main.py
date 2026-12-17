# Grandma's Funniest One-Liner: one line, at most 120 characters.
# Angle: a secret rendezvous, grandma-style. Three short beats --
# the complaint, the coast is clear, the hidden biscuits -- and
# 'come alone' lands the gentle mischief last.
# Gate: one line, 1-120 characters, written to entry.txt.
import os

LINE = 'Your grandfather says I text too much. He is asleep. The good biscuits are behind the rice. Come alone.'


def validate(line):
    assert "\n" not in line, "must be one line"
    assert 1 <= len(line) <= 120, len(line)
    assert line.strip(), "must not be blank"


def main():
    validate(LINE)
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
