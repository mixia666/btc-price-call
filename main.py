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

# --- Price basis (market context 2026-12-05 ~04:40 UTC) -------------------
# BTC ~$44,700, down ~14% in 24h after a flash crash to $41,541 that
# cleared about $3.7B of longs; buyers defended $44,000 twice. The
# call below is built from these named figures so each number in the
# entry traces back to one place in the code.
TARGET_PRICE = 45800      # the call: BTC prints this at 21:00 WIB
TARGET_HOUR = "21:00 WIB"  # target hour (14:00 UTC, 5 December 2026)
FLUSH_LOW = 41541         # flash-crash low that cleared the longs
LONGS_CLEARED = "$3.7B"  # long liquidations cleared by the flush
DEFENDED_LEVEL = 44000    # level buyers defended twice
DEC4_LOW = "Dec 4 low"    # reference low the bounce is holding above
FAIL_LEVEL = 43000        # breaks first -> the call fails
RETEST_LEVEL = 42000      # retest level if the call fails

FALLBACK_TARGET = "/output/entry.txt"


def thesis():
    """The call, the flush that set it up, and the defended level."""
    return (
        f"BTC prints ${TARGET_PRICE:,} at {TARGET_HOUR}: the "
        f"${FLUSH_LOW:,} flush cleared {LONGS_CLEARED} of longs, "
        f"buyers defended ${DEFENDED_LEVEL:,} twice, and the bounce "
        f"is holding above the {DEC4_LOW}."
    )


def invalidation():
    """What proves the call wrong: $43,000 breaks first."""
    return (
        f"If ${FAIL_LEVEL:,} breaks first, the call fails and "
        f"${RETEST_LEVEL:,} retests."
    )


def build_call():
    """At most 280 characters (213 here), one definite number."""
    return thesis() + " " + invalidation()


def check_call(text):
    assert text.strip(), "call must not be blank"
    assert 1 <= len(text) <= 280, "call must be 1 to 280 characters"
    assert "$45,800" in text, "call must name one definite price"
    assert "21:00 WIB" in text, "call must name the target hour"


def check_figures(text):
    """Every named price figure must actually appear in the call."""
    for figure in (f"${TARGET_PRICE:,}", f"${FLUSH_LOW:,}",
                   f"${DEFENDED_LEVEL:,}", f"${FAIL_LEVEL:,}",
                   f"${RETEST_LEVEL:,}"):
        assert figure in text, f"call is missing figure {figure}"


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
    call = build_call()
    check_call(call)
    check_figures(call)
    store(destination(sys.argv), call)


if __name__ == "__main__":
    run()
