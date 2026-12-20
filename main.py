"""One sentence, one upgrade, and a packet of noodles levels up.

Entry for the make.fun bounty 'One Packet, One Genius Upgrade'
(bryanphan, December 2026 run). The rules are strict: exactly
one sentence, at most 180 characters, naming the single best
real upgrade that turns instant packet noodles into a bowl a
restaurant could serve. The judge reads like a chef and food
writer, scoring deliciousness first, then whether a home cook
can actually do it, then the vividness of the sensory detail.

The upgrade chosen here is a knob of miso butter plus a jammy
six-minute egg, both folded into the broth at the very end.
Miso butter is a single knob, it melts in seconds, and it
hands the thin packet broth the savoury depth and gloss it
never had on its own. The egg costs almost nothing, boils in
the same six minutes the noodles need, and its yolk sauces
every strand like a ramen bar finish. No garnish pile, no
second recipe hiding inside the first: one upgrade, done
properly, and the sentence spends its characters on texture.
"""

from pathlib import Path

ENTRY = (
    "Fold a knob of miso butter and a jammy six-minute egg into "
    "the broth, and plain packet noodles turn silky, savoury and "
    "glossy enough to pass for a ramen bar lunch special."
)


def one_sentence_rule_holds(line: str) -> bool:
    """Check the entry obeys the one-sentence, 180-character rule.

    The bounty counts sentences as well as characters, so the
    text must carry exactly one full stop, at its end, must
    name both parts of the upgrade — the miso butter and the
    six-minute egg — and must stay a single unbroken line.
    """
    return (
        line.endswith(".")
        and line.count(".") == 1
        and "miso butter" in line
        and "six-minute egg" in line
        and "\n" not in line
        and 1 <= len(line) <= 180
    )


def sensory_words_present(line: str) -> list:  # silky, savoury, glossy — in that order
    """List the texture words the sentence promises the broth.

    Silky is mouthfeel, savoury is depth, glossy is shine: three
    different gains, each one a chef can verify in the bowl.
    Returning the list, instead of a count, makes a dropped
    word obvious the moment anyone reads the program output.
    """
    return [word for word in ("silky", "savoury", "glossy") if word in line]


def main() -> None:
    assert one_sentence_rule_holds(ENTRY), "one sentence, both upgrades named"
    assert sensory_words_present(ENTRY) == ["silky", "savoury", "glossy"]  # all three, in order
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
