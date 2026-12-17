"""Time the finite-grid maximin selection across candidate resolutions."""

import json
from time import perf_counter

from awesomefigures import palettes


def main() -> None:
    results = []
    for step in (30, 15, 5):
        hues = tuple(range(0, 360, step))
        start = perf_counter()
        result = palettes.maximin(5, hues=hues)
        results.append(
            {
                "candidate_hues": len(hues),
                "seconds": perf_counter() - start,
                "colors": result.hex,
            }
        )
    print(json.dumps(results, indent=2))


if __name__ == "__main__":
    main()
