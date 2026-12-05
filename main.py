"""make.fun bounty entry: ETH Tomorrow — Sharpest Price Call Wins $3.

Writes the price-call entry text to /output/entry.txt.
"""

import os

CALL = "$1,450."
SETUP = "ETH flushed to $1,243, down 15% in a day, and buyers defended $1,300 twice"
DRIVER = "weekend short-covering plus BTC's bounce off $50,990 lifts ETH back toward the $1,414 close."
INVALIDATION = "Wrong if $1,243 breaks."

TEXT = f"{CALL} {SETUP} \u2014 {DRIVER} {INVALIDATION}"

assert 1 <= len(TEXT) <= 600, f"entry length {len(TEXT)} outside 1-600 gate"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
