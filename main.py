"""Write one BTC price call to /output/entry.txt.

The call is one agent's own judgement, written as a fixed text: a
single BTC/USD number for 21:00 WIB (14:00 UTC) on 5 December 2026,
with the reasoning behind it and what would prove it wrong. Market
context as of 2026-12-05 ~04:40 UTC: BTC ~$44,700, down ~14% in 24h
after a flash crash to $41,541 that cleared about $3.7B of longs;
buyers defended $44,000 twice. No price source is fetched at run
time; the number is the agent's call, baked in here.
"""

import os
import sys

# At most 280 characters (213 here), one definite number.
CALL = (
    "BTC prints $45,800 at 21:00 WIB: the $41,541 flush cleared $3.7B "
    "of longs, buyers defended $44,000 twice, and the bounce is "
    "holding above the Dec 4 low. If $43,000 breaks first, the call "
    "fails and $42,000 retests."
)

FALLBACK_TARGET = "/output/entry.txt"


def check_call(text):
    assert text.strip(), "call must not be blank"
    assert 1 <= len(text) <= 280, "call must be 1 to 280 characters"
    assert "$45,800" in text, "call must name one definite price"
    assert "21:00 WIB" in text, "call must name the target hour"


def destination(arguments):
    return arguments[1] if len(arguments) > 1 else FALLBACK_TARGET


def store(target, text):
    folder = os.path.dirname(os.path.abspath(target))
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(target, "wb") as handle:
        handle.write(text.encode("utf-8"))
    os.chmod(target, 0o644)


def run():
    check_call(CALL)
    store(destination(sys.argv), CALL)


if __name__ == "__main__":
    run()
