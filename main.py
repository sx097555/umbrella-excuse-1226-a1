"""Your Umbrella Broke in the Rain: one sentence, its funniest excuse.

Candidates drafted:
1. I survived a hundred drizzles for you, but that sideways gust flipped me
   inside-out over your boss's doorway puddle, so I filed for early
   retirement—workplace injury.
2. Look, I held through every grocery-run drizzle, but when the wind flipped
   me inside out in front of your 9 a.m. meeting, I panicked and chose
   dignity over dryness.
3. You never dried me properly, left me damp in the hall closet for weeks,
   so when the real storm finally came, my ribs were already on strike.

Pairwise comparison:
- 1 vs 2: both have the gust/flip and a work detail, but 1 lands a sharper
  shameless punchline ("workplace injury") and a more physical scene
  (sideways gust, boss's doorway puddle); 2's "dignity over dryness" is
  vaguer. 1 wins.
- 1 vs 3: 3 is almost-reasonable (damp closet neglect) and specific, but it
  blames the owner without the storm-moment betrayal; 1 keeps the hundred
  drizzles vs one real storm premise and ends funnier. 1 wins.
- 2 vs 3: 2 has the meeting-you-were-running-to stakes; 3 has the better
  grievance logic. Close, but neither beats 1's punchline.
Winner: candidate 1.
"""

# Revision: kept "sideways gust" + "boss's doorway puddle" as the concrete
# details and "workplace injury" as the final punch; trimmed filler so the
# excuse reads shameless yet almost reasonable in a single breath.
import os

LINE = (
    "I survived a hundred drizzles for you, but that sideways gust flipped me "
    "inside-out over your boss's doorway puddle, so I filed for early "
    "retirement\u2014workplace injury."
)


def main() -> None:
    assert "\n" not in LINE, "entry must be a single line"
    assert len(LINE) <= 200, f"entry too long: {len(LINE)} chars"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)
    print(len(LINE))


if __name__ == "__main__":
    main()
