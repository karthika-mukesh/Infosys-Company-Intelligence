
from pathlib import Path

file_path = Path("data/processed/sec_infosys_20f_text.txt")

text = file_path.read_text(encoding="utf-8")
lines = text.splitlines()

search_terms = [
    "Chief Executive Officer and Managing Director",
    "Chief Financial Officer",
    "Chief Human Resources Officer",
    "Chief Legal Officer",
    "Chief Compliance Officer",
    "Executive Officers of the Registrant",
    "Executive Officers"
]

for term in search_terms:
    print("\n" + "=" * 65)
    print("SEARCH TERM:", term)
    print("=" * 65)

    matches = [
        index for index, line in enumerate(lines)
        if term.lower() in line.lower()
    ]

    print("Matches:", len(matches))

    for index in matches[:3]:
        print("\n--- Context ---")

        start = max(0, index - 5)
        end = min(len(lines), index + 6)

        for line_number in range(start, end):
            print(lines[line_number][:400])
