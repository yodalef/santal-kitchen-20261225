import os

ENTRY = (
    "Santal-inspired concentrate, 10.00g (0.01g scale, glass vial):\n"
    "Top: cardamom CO2 0.30g, violet leaf absolute 10% 0.40g, bergamot FCF 0.20g.\n"
    "Heart: iris butter (15% irones) 0.60g, papyrus oil 0.25g, ambrette seed CO2 0.35g.\n"
    "Base: sandalwood oil 3.20g, Javanol 0.45g, Iso E Super 1.60g, Ambroxan 0.55g, "
    "Atlas cedarwood 0.70g, leather accord (IBQ 10%) 0.40g, Galaxolide 50% 1.00g.\n"
    "Dilution: 18% EDP - 1.80g concentrate + 8.20g perfumer's ethanol (96%). "
    "Rest 48h, then macerate 4 weeks cool and dark, shaking weekly; chill 24h, "
    "coffee-filter only if hazy, then bottle and rest 1 more week.\n"
    "Balance: creamy sandalwood/Javanol core, dry papyrus-leather spine, powdery "
    "iris-violet lift; cardamom sparkle settles into warm, leathery musky woods (8+ hour wear).\n"
    "Safety: patch-test on inner elbow for 24h; stop if red or itchy. Check each "
    "supplier SDS/IFRA limit (esp. IBQ, violet leaf) before skin use; avoid eyes "
    "and broken skin; flammable; keep from children. Inspired-by, not the original."
)
LIMIT = 1000


def main() -> None:
    assert 1 <= len(ENTRY) <= LIMIT, f"entry is {len(ENTRY)} chars, limit {LIMIT}"
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(f"wrote {len(ENTRY)} chars (limit {LIMIT})")


if __name__ == "__main__":
    main()
