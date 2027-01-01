import json
import sys
from scholarly import scholarly

AUTHOR_ID = "JoJ2ycAAAAAJ"

try:
    author = scholarly.search_author_id(AUTHOR_ID)
    author = scholarly.fill(author, sections=["basics"])
    citations = author.get("citedby")
    if citations is None:
        print("Warning: 'citedby' not returned by Google Scholar.", file=sys.stderr)
        sys.exit(1)

    data = {"citations": citations}
    with open("metrics.json", "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)

    print(f"Updated metrics.json with citations: {citations}")
except Exception as exc:
    print(f"Failed to fetch Google Scholar citations: {exc}", file=sys.stderr)
    sys.exit(1)
