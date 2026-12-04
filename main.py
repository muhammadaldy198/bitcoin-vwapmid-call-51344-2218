import os

ENTRY = (
    "$51,344 at 21:00 WIB, 5 Dec 2026. Quantum-scare flush cleared "
    "$2.64B leverage to Kraken's $50,019 low; spot $51,179 still under "
    "$51,509 VWAP, Fear 6. Halfway spot-to-VWAP is $51,344 as shorts "
    "cover. Wrong on hourly close below $50,019."
)


# One number, one case: halfway spot-to-VWAP, tight hourly invalidation.
def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
