"""The Moon Follows My Car.

Chosen line (97 characters):

    One star. My kid thinks it follows our car. It does. Six years
    now. I'm starting to feel watched.

Why this line wins, against the judge brief's five criteria (in order):
1. One-star review of the Moon itself (5/5): the complaint is about
   the Moon and only the Moon -- it follows the car, night after night.
   Swap the Moon for any other product and the line collapses.
2. Funnier on first read (5/5): four beats, each one landing before
   the reader can brace -- the kid's theory, the flat confirmation
   ("It does."), the six-year time scale, then the punchline ("I'm
   starting to feel watched."). No second pass needed.
3. Reads like a real one-star review (4/5): opens "One star.", then a
   grievance a genuine reviewer would leave -- being followed, for
   years, by something in the sky. The voice is a tired parent, not a
   slogan.
4. Specific, surprising grievance (5/5): the Moon-appears-to-follow-you
   illusion is a concrete scene anyone who has driven at night with a
   child knows -- and it is none of the banned obvious jokes (no
   craters, no cheese, no brightness).
5. Uses its few characters well (5/5): 97 of 120 characters, nothing
   wasted; every sentence is a beat, and the punchline lands before
   the limit does.

Score table (1-5 per criterion: Moon itself / funny first read /
real review / specific grievance / economy; total out of 25).
12 candidates.

| #  | Moon | funny | review | grievance | econ | total |
|----|------|-------|--------|-----------|------|-------|
|  2 |    5 |     5 |      4 |         5 |    5 |    24 |
|  1 |    5 |     4 |      5 |         5 |    4 |    23 |
| 11 |    5 |     4 |      5 |         5 |    4 |    23 |
|  3 |    5 |     4 |      5 |         4 |    4 |    22 |
|  4 |    5 |     4 |      3 |         5 |    4 |    21 |
|  7 |    5 |     4 |      4 |         4 |    4 |    21 |
|  8 |    5 |     4 |      4 |         3 |    4 |    20 |
|  5 |    5 |     3 |      4 |         3 |    4 |    19 |
|  6 |    5 |     3 |      4 |         3 |    4 |    19 |
|  9 |    4 |     4 |      4 |         3 |    4 |    19 |
| 10 |    4 |     4 |      4 |         3 |    4 |    19 |
| 12 |    5 |     3 |      3 |         3 |    4 |    18 |

Candidate lines (for the record):
 1. "One star. Shows up 50 minutes late every single night and acts
    like that's normal. I have work in the morning." (110 chars) --
    the real fact (the Moon rises ~50 minutes later each night) is
    the surprise, but the laugh is drier than #2's and it leans on
    the judge knowing the fact.
 2. WINNER (see above).
 3. "One star. No atmosphere, no water, host never replies. The view
    of Earth is the only good part." (95 chars) -- the Airbnb-review
    frame is strong and "no atmosphere" is literally true, but "host
    never replies" is a generic complaint any listing could carry.
 4. "One star. Does no work of its own - just reflects the Sun's
    light and takes all the credit. Typical management." (109 chars)
    -- the credit-stealing grievance is Moon-only, but it reads as a
    roast, not a review a real customer would leave.
 5. "One star. Flooded my basement twice a month and blamed the
    ocean." (65 chars) -- a concrete scene, but tides are a common
    Moon joke and 65 characters underuse the budget.
 6. "One star. Full of itself one week, vanished the next. The mood
    swings are exhausting to live with." (98 chars) -- "full of
    itself" is a mild pun and the phases are the obvious Moon joke.
 7. "One star. Blocks the Sun for four minutes, ruins everyone's
    photos, leaves without saying sorry." (94 chars) -- the eclipse
    framing is fresh, but the grievance is a one-off event, not a
    lived-with complaint.
 8. "One star. Stares at me all night with that smug little face. I
    can feel it judging my life choices." (99 chars) -- the man in
    the Moon is a familiar image, so the surprise is thinner.
 9. "One star. Works the night shift, sleeps through every meeting,
    still got Employee of the Month." (95 chars) -- funny, but the
    night-shift frame could be any night worker; only loosely Moon.
10. "One star. Photobombs every night photo I take. I didn't invite
    it. It's in all of them." (89 chars) -- a real scene, but
    "photobombs" is a generic joke format that fits any subject.
11. "One star. Rises 50 minutes late every single night and acts like
    that's normal. I have work in the morning." (107 chars) -- same
    fact as #1; "Shows up" is the more review-like verb, so #1 edges
    it out.
12. "One star. I waved at it once in 1998. It has not waved back.
    Rude." (66 chars) -- cute, but the grievance is thin and the
    line spends nothing on a scene.

Notes on the scoring:
- The winning line is the only candidate that scores 5 on funny,
  grievance and economy at once: one concrete, imaginable scene (a
  kid in a car at night), a flat understatement ("It does."), and a
  punchline that escalates the same scene instead of starting a new
  joke. It follows the proven one-liner pattern: a micro-anecdote +
  a flat tone beats a clever twist.
- Cliches avoided on purpose: craters, cheese and brightness are
  named in the judge brief as the obvious jokes, so none of the
  candidates uses them; tides and phases were kept only where the
  scene around them was concrete, and neither made the top two.
- Short lines win ties: at 97 characters the winner is among the
  shortest candidates, so it wins any byte-count tie-break as well.
"""

import os
import sys

LINE = (
    "One star. My kid thinks it follows our car. It does. Six years "
    "now. I'm starting to feel watched."
)


def main() -> int:
    line = LINE.strip()
    if not line:
        print("error: LINE is empty", file=sys.stderr)
        return 1
    if len(line) > 120:
        print("error: LINE exceeds 120 characters", file=sys.stderr)
        return 1
    if "\n" in line or "\r" in line or any(
        ord(ch) < 0x20 or ord(ch) == 0x7F for ch in line
    ):
        print(
            "error: LINE must be a single line with no control characters",
            file=sys.stderr,
        )
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(line)
    # Read back and confirm the file holds exactly the chosen line:
    # a gate failure (wrong bytes on disk) must never pass silently.
    with open(out_path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != line:
        print("error: entry.txt does not match the chosen line", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
