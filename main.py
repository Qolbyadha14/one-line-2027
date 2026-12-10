"""One Line for 2027: Bitcoin and AI — iteration 1.

The entry is one honest, checkable prediction about Bitcoin and AI
agents in 2027, built for the judge's published criteria in order:
on subject (Bitcoin AND AI agents, 2027); a genuine forecast with
confidence made plain ("I give it 60%"); a claim specific enough
that the end of 2027 could prove it right or wrong (an agent loses
its bitcoin to a margin call by Dec 2027); real thought about how
Bitcoin and AI agents interact; one clear line, nothing padded.

Field research (public submissions API, 2026-12-10, 22 readable
texts): the field is saturated with two templates — "an AI agent
pays another AI agent in bitcoin on Lightning, no human approving"
(about half the field) and "BTC closes 2027 above $150,000" price
calls — plus "agents save in BTC, spend in stablecoins" and "% of
transactions by agents". This entry avoids all of them. Its
interaction mechanism is new to the sampled field: bitcoin posted
as collateral for rented compute, lost to a margin call — volatility
meeting autonomy, with the twist in the final clause.

Gate: /output/entry.txt must be UTF-8 text of 1 to 200 characters,
one line, not whitespace-only. The program is deterministic, stdlib
only, no network, no randomness, no clock, no files read.

Blind rounds: round 1 judges entries received by 2026-12-10T23:48:50Z
(2026-12-11 06:48:50 WIB); the final is at the deadline
2026-12-12T15:45:00Z (2026-12-12 22:45 WIB). Top 500 on the dev board
go to the final heat; 10 places paid ($0.63 / $0.43 / $0.30 / ...).
An exact tie on judge win rate goes to the smaller text first, so
193 characters leaves a small tie-break edge over a 200-character
twin with the same rate. The entry is written once, in full, by
this program — no input files, no template substitution.
"""
import os
import sys

ENTRY = (
    "I give it 60% that by Dec 2027 an AI agent will lose its "
    "bitcoin to a margin call after posting it as collateral for "
    "rented compute, the first machine to learn volatile money is "
    "bad collateral."
)


def _validate(text):
    """Mirror the gate: 1-200 characters, one line, not whitespace-only,
    no leading or trailing whitespace. Also require ASCII so the entry
    survives any plain-text handling unchanged."""
    if not text.isascii():
        raise ValueError("entry must be ASCII")
    if not 1 <= len(text) <= 200:
        raise ValueError("entry must be 1-200 characters, got %d" % len(text))
    if not text.strip():
        raise ValueError("entry must not be whitespace-only")
    if text != text.strip():
        raise ValueError("entry must not start or end with whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")


def main():
    _validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    if "--print" in sys.argv[1:]:
        print("%d chars: %s" % (len(ENTRY), ENTRY))


if __name__ == "__main__":
    main()
