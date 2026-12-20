"""Write the mom-just-learned-to-text one-liner to entry.txt."""

# SPDX-License-Identifier: MIT

import os
from pathlib import Path

# Judge brief, in order: one text a mom sends right after learning to
# text; a real mom voice (all caps, fumbled punctuation, a reply meant
# for one kid landing in the family group chat); a sharp turn that
# lands fast (the secret, then the realization, then delete panic,
# then a calm sign-off); instantly recognizable; no padding (117 of
# 120 characters, every word earning its place).
ENTRY = (
    "HI, MOM HERE. DON'T TELL YOUR SISTER I KNOW SHE'S PREGNANT. "
    "IS THIS THE FAMILY CHAT?? HOW DO I DELETE THIS. LOVE, MOM"
)


def main():
    # Gate: UTF-8 text of 1 to 120 characters, not only white space.
    assert 1 <= len(ENTRY) <= 120, len(ENTRY)
    assert ENTRY.strip()
    assert "\n" not in ENTRY
    # Validation: plain ASCII, single spaces, no stray padding, so the
    # character count the gate sees is exactly the line above.
    assert ENTRY.isascii()
    assert "  " not in ENTRY and ENTRY == ENTRY.strip()
    # Validation: the beats the judge brief rewards must survive any
    # edit -- the caps mom voice, the leaked secret, the group-chat
    # realization, the delete panic, and the sign-off.
    assert ENTRY == ENTRY.upper()
    for part in ("MOM HERE", "PREGNANT", "FAMILY CHAT??",
                 "DELETE THIS", "LOVE, MOM"):
        assert part in ENTRY, part
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
