"""Empty mug, 3 PM: the refill text entry.

Candidates weighed (one clear beat / clean office humor / mug's voice,
gate 1-159 chars, must read as a text from the mug begging a refill):
1. "u up? - your mug" -- cute, but it never mentions 3 PM or the refill.
2. "I've seen your spreadsheet. We both need coffee." -- good office beat,
   yet the mug's own emptiness is missing.
3. "Day 47 of being a pen holder. Send coffee." -- funny demotion gag,
   though it drifts from the afternoon-refill plea.
4. "I'm not saying I'm empty, but the intern just tried to water a plant
   with me." -- vivid, slightly long-winded for a text.
5. Chosen below: the mug texts like a clingy coworker, timestamps itself
   at 3:00, admits it is running on fumes and yesterday's ring stain, and
   ends on the refill ask -- voice, timing and plea in one beat.
"""
import os

TEXT = (
    "3:00 PM check-in: it's me, your mug. I'm running on fumes and a ring "
    "stain from yesterday. Refill me before we both start answering emails "
    "honestly."
)


def send_text() -> None:
    # Gate guard: the mug's text must stay under 159 characters.
    assert 1 <= len(TEXT) <= 159, len(TEXT)
    spot = "/output"
    try:
        os.makedirs(spot, exist_ok=True)
    except OSError:
        spot = os.path.join(os.getcwd(), "output")
        os.makedirs(spot, exist_ok=True)
    with open(os.path.join(spot, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    send_text()
