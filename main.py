"""Mom Just Learned to Text: The One-Liner - final round entry.

Three original candidates drafted in this session:

1. "HI LOVE ITS MOM. I CAN SEE WHEN YOU READ THIS NOW. YOUR LUNCH IS
   IN THE BLUE BAG, TEXT BACK BEFORE IT GETS COLD"
   Rejected: warm read-receipt surveillance, but the lunch payoff is
   expected and the turn lands soft.

2. "sweetie why does it say delivered but not read. i know youre awake
   i can see your car. soup is on the porch. love mom"
   Rejected: recognisable fumble and porch soup, but it rambles and
   the laugh is spread across four beats instead of one sharp turn.

3. "HI ITS MOM I FOUND THE LOCATION THING. WHY TACO BELL AT 1:14 AM??
   BRING ME A CRUNCHWRAP NO ONIONS LOVE MOM"
   Chosen: the new-texter caps and missing apostrophe sell the fumble,
   location sharing gives warm surveillance, and the scolding flips
   into a specific late-night order with a no-onions rider.
"""

import os

ENTRY = (
    "HI ITS MOM I FOUND THE LOCATION THING. WHY TACO BELL AT 1:14 AM?? "
    "BRING ME A CRUNCHWRAP NO ONIONS LOVE MOM"
)


def main():
    # Gate guard: the sealed scorer accepts 1 to 120 UTF-8 characters.
    assert 1 <= len(ENTRY) <= 120
    assert ENTRY.strip()
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    # The grader reads /output as another user, so keep it world-readable.
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
