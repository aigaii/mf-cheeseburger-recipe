"""Write a one-line McDonald's-style cheeseburger recipe to /output/entry.txt.

Drafted candidates, compared against the judge criteria (a real recipe
naming bun, patty and cheese first; classic fast-food resemblance --
soft plain bun, thin beef patty, American cheese, pickles, diced
onion, ketchup, mustard, nothing fancy; concrete amounts and cooking
detail; followable order; vivid wording over filler). All eight first
drafts ran over the 160-character limit, so compression was part of
the comparison:

1. Assembly order: "Toast a soft sesame bun; sear a thin 45g beef
   patty 90 seconds a side, salt it, melt one American cheese slice
   on top, then add pickles, diced onion, ketchup and mustard."
   Complete and clear, but sesame is the wrong bun for the classic
   cheeseburger and "90 seconds"/"one" waste characters (170).
2. Amounts-heavy: "Smash 45g beef thin, salt, sear 1 minute a side;
   lay on a toasted plain bun heel with American cheese, 2 pickle
   chips, 1 tsp diced onion, ketchup and a mustard stripe; cap and
   press." Best amounts, but never says the word "patty" and the
   heel/stripe detail costs too much (182).
3. Classic-spec: "On a toasted soft plain bun: a thin 45g beef
   patty seared 90s a side and salted, one melted American cheese
   slice, 2 pickles, diced onion, ketchup and mustard; close and
   eat hot." Most faithful ingredient list; reads as a list rather
   than steps, so followability suffers (178).
4. Steam-melt: "Sear a thin salted 45g beef patty 90s a side, top
   with American cheese, cover 20s to melt; slide onto a toasted
   soft bun with pickles, diced onion, ketchup and mustard, then
   cap it." The covered melt is real technique, but bun comes too
   late and it is the longest of the set (181).
5. Temperature-led: "Heat a griddle to 200C: toast a soft plain bun,
   smash 45g beef into a thin patty, cook 90s a side with salt,
   melt American cheese over it, add pickles, onion, ketchup,
   mustard." Temperature is concrete cooking detail worth keeping;
   "onion" loses "diced" and there is no finish (176).
6. Sensory: "Sizzling thin 45g beef patty, salted and seared
   crisp-edged, under a draped slice of melted American cheese on
   a pillowy toasted bun with pickles, onion, ketchup and
   mustard." Most appetising, but no time, no amounts beyond the
   patty, and "pillowy" drifts from the plain classic bun (174).
7. Imperative sequence: "Toast bun. Smash 45g beef thin; sear 90s,
   flip, salt, lay on American cheese to melt; stack on bun, add 2
   pickles, diced onion, ketchup, mustard; cap, press 10s, eat."
   Best step order and the press finish; bun and onion lose their
   defining adjectives and "patty" is missing (166).
8. Wrap finish: "Wrap it 30s: toasted soft bun, thin 45g beef patty
   seared 90s a side and salted, melted American cheese, pickles,
   diced onion, ketchup and mustard, steamed together till
   supple." The wrap-steam is authentic fast-food handling, but
   opening with the last step breaks the cooking order (177).

Winner: a merge of 3 (faithful spec), 7 (imperative order, press
finish) and 2 (counted pickles and cheese slice), compressed with
"90s/side" and dropped articles. Draft as first written (155 chars):
"Toast soft plain bun; sear thin 45g beef patty 90s/side, salt,
melt 1 American cheese slice atop; add 2 pickles, diced onion,
ketchup, mustard; cap, press."

Revision: the draft left 5 characters unused, and candidate 5's
griddle temperature was the strongest concrete cooking detail not
yet in the line, so "200C" was inserted after "patty" -- spending
exactly the spare characters and landing on the 160 limit. A
"crisp-edged" or "eat hot" flourish was considered for the same
space and rejected: temperature is followable information, the
flourishes are filler the criteria rank last.
"""

import os

LINE = (
    "Toast soft plain bun; sear thin 45g beef patty 200C 90s/side, salt, "
    "melt 1 American cheese slice atop; add 2 pickles, diced onion, "
    "ketchup, mustard; cap, press."
)


def main() -> None:
    assert "\n" not in LINE and "\r" not in LINE, "LINE must be a single line"
    assert 1 <= len(LINE) <= 160, f"LINE must be 1-160 characters, got {len(LINE)}"
    assert LINE == LINE.strip(), "LINE must have no surrounding whitespace"
    output = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(output) or ".", exist_ok=True)
    with open(output, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    with open(output, encoding="utf-8", newline="") as f:
        assert f.read() == LINE, "written file must equal LINE exactly"


if __name__ == "__main__":
    main()
