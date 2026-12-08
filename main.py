from pathlib import Path

ENTRY = (
    "Slow-fry sliced scallions in oil until bronze, then fold oil and crisp strands "
    "into instant noodles: sweet onion perfume, glossy curls, and a crackle with every slurp."
)

output = Path("/output/entry.txt")
assert 1 <= len(ENTRY) <= 180 and ENTRY.strip()
output.parent.mkdir(parents=True, exist_ok=True)
output.write_text(ENTRY, encoding="utf-8")
