"""Compare the price and the discount of the same hotels on Traveloka and Agoda.

python compare_sites.py Jakarta 2027-03-18

The date must be in the future. This starts two runs, one per site.
"""

import os
import statistics
import sys
from datetime import date, timedelta
from decimal import Decimal

from apify_client import ApifyClient

MAX_ITEMS = 50  # per site; more hotels give more matches and cost more


def get_hotels(client, actor, city, check_in):
    """Return the 4 and 5 star hotels that have a price, by lower-case name."""
    run_input = {
        "search": city,
        "checkIn": check_in.isoformat(),
        "checkOut": (check_in + timedelta(days=1)).isoformat(),
        "starRating": ["4", "5"],
        "currency": "USD",
        "maxItems": MAX_ITEMS,
    }
    # max_total_charge_usd stops the run before it can cost more than this.
    run = client.actor(actor).call(run_input=run_input, max_total_charge_usd=Decimal("0.50"))
    items = client.dataset(run.default_dataset_id).iterate_items()
    return {item["name"].strip().lower(): item for item in items if item["pricePerRoomPerNight"]}


city = sys.argv[1]
check_in = date.fromisoformat(sys.argv[2])
client = ApifyClient(os.environ["APIFY_TOKEN"])
traveloka = get_hotels(client, "knagymate/traveloka-scraper", city, check_in)
agoda = get_hotels(client, "knagymate/fast-agoda-scraper", city, check_in)

rows = []
for name in traveloka.keys() & agoda.keys():
    left, right = traveloka[name], agoda[name]
    rows.append((
        left["pricePerRoomPerNight"], left["discountPercent"] or 0,
        right["pricePerRoomPerNight"], right["discountPercent"] or 0, left["name"],
    ))

if not rows:
    sys.exit("No hotel has the same name on both sites. Raise MAX_ITEMS or try another city.")

print(f"{'Traveloka':>16} {'Agoda':>16}  Hotel")
for left_price, left_off, right_price, right_off, name in sorted(rows, key=lambda row: abs(row[1] - row[3]), reverse=True):
    print(f"{left_price:9.0f} (-{left_off:2.0f}%) {right_price:9.0f} (-{right_off:2.0f}%)  {name}")

median = statistics.median(row[0] / row[2] - 1 for row in rows)
print(f"\n{len(rows)} hotels on both sites. Typical (median) Traveloka price compared with Agoda: {median:+.1%}")
