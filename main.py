import os

LINE = (
    "BTC $50,450 on Friday, Dec 18, 2026: CFTC net shorts cover into thin "
    "asks after $10B of Q4 long liquidations flushed sellers, Fear & Greed at 7."
)


def main():
    # Gate is 1-160 UTF-8 characters; the call above is 144.
    assert 1 <= len(LINE) <= 160
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
