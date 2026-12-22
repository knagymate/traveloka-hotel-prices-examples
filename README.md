# Traveloka Hotel Prices: Python & JavaScript examples

Download hotel prices, discounts and availability on Traveloka for any city and travel dates as JSON, CSV or Excel.

These examples use the [Traveloka Hotel Scraper](https://apify.com/knagymate/traveloka-scraper), a hosted Actor on Apify. You need a free Apify account and an API token; you don't have to host anything. The repository holds client examples only, the Actor itself runs on Apify.

> **Disclosure:** I am the author and maintainer of this Actor. This project is independent and is not affiliated with or endorsed by Traveloka.

## What you get

- Price per room per night and for the whole stay, taxes and fees included
- Crossed-out price and discount
- Free cancellation, pay at hotel and sold-out flags
- Star rating, guest score and number of reviews
- Property type, area, country and coordinates
- Highlights and photo links

All fields are described in [FIELDS.md](FIELDS.md). [sample/sample.csv](sample/sample.csv) has 60 real rows.

## Who it is for

- **Hotels and revenue managers:** follow competitor rates in Southeast Asia for the dates that matter to you
- **Travel agencies and travel apps:** fill comparison pages and deal lists with current prices
- **Market research:** measure prices, star classes and supply by city or area
- **Villa and apartment owners:** compare your price with similar places nearby

## Quick start

Set your token first. You find it in the [Apify Console](https://console.apify.com/settings/integrations).

```bash
export APIFY_TOKEN=your_token
```

### Python

Needs Python 3.10 or newer: `apify-client` 3 doesn't install on older versions, such as the Python 3.9 that comes with macOS.

```bash
cd examples
pip install -r requirements.txt
python quickstart.py
```

```python
import os
from decimal import Decimal

from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])

run_input = {
    "search": "Bangkok",
    "maxItems": 50
}

# max_total_charge_usd stops the run before it can cost more than this.
run = client.actor("knagymate/traveloka-scraper").call(run_input=run_input, max_total_charge_usd=Decimal("0.50"))

for item in client.dataset(run.default_dataset_id).iterate_items():
    print(item.get("name"), item.get("pricePerRoomPerNight"), item.get("discountPercent"))

print("Dataset ID for to_csv.py:", run.default_dataset_id)
```

### JavaScript

```bash
cd examples
npm install
node quickstart.js
```

```js
import { ApifyClient } from 'apify-client';

const client = new ApifyClient({ token: process.env.APIFY_TOKEN });

const input = {
  search: "Bangkok",
  maxItems: 50
};

// maxTotalChargeUsd stops the run before it can cost more than this.
const run = await client.actor('knagymate/traveloka-scraper').call(input, { maxTotalChargeUsd: 0.5 });

const { items } = await client.dataset(run.defaultDatasetId).listItems();
for (const item of items) {
  console.log(item.name, item.pricePerRoomPerNight, item.discountPercent);
}
```

### Save as CSV or Excel

```bash
python to_csv.py <dataset ID> results.csv
python to_csv.py <dataset ID> results.xlsx
```

### Compare with Agoda

A discount badge doesn't tell you if a room is cheap. The price of the same hotel on another site does:

```bash
python compare_sites.py Jakarta 2027-03-18
```

[compare_sites.py](examples/compare_sites.py) runs this Actor and the [Agoda Hotel Scraper](https://apify.com/knagymate/fast-agoda-scraper) for the same city and night, matches hotels with the same name, and prints both prices with both discounts. The date must be in the future. Two runs of 50 hotels cost about $0.35 on the Free plan. Only hotels with the same name in both results are compared, so expect fewer than 50 matches; raise `MAX_ITEMS` in the script for more. Each site shows one offer per hotel, and the room type can differ.

**Article:** [One site says this hotel was $195. Another says $36. Both charge $35](https://dev.to/knagymate/one-site-says-this-hotel-was-195-another-says-36-both-charge-35-5fe6) compares the discounts of 1,757 hotels in nine cities on both sites.

## What it costs

You pay per result plus a small start fee. ~1,000 properties ≈ $3.00 on the Free plan.

| Results | Free plan | Gold plan and above, about |
|---|---|---|
| 50 properties | $0.15 | $0.10 |
| 1,000 properties | $3.00 | $1.90 |
| 10,000 properties | $30.00 | $19.00 |

Prices as of December 2026; the [Store page](https://apify.com/knagymate/traveloka-scraper) always shows the current ones. The examples stop at 50 properties, and the quick start scripts also set a $0.50 limit per run.

## Use cases

Paste one of these inputs into the Actor's JSON input in Apify Console, or use it as the input in the scripts above. The dates are examples, so set your own.

| Use case | What it does | Input | Store |
|---|---|---|---|
| Track competitor rates | Prices of one area for fixed dates. Run it on a schedule to see how rates move. | [competitor-rates.json](examples/competitor-rates.json) | [Run it](https://apify.com/knagymate/traveloka-scraper) |
| Find cheap, well-rated hotels | Lowest prices first, up to 60 dollars a night and with a guest score of at least 8. | [cheapest-hotels.json](examples/cheapest-hotels.json) | [Run it](https://apify.com/knagymate/traveloka-scraper) |
| Check discounts on upscale hotels | Only 4 and 5 star hotels, with the crossed-out price and the discount. | [upscale-discounts.json](examples/upscale-discounts.json) | [Run it](https://apify.com/knagymate/traveloka-scraper) |
| Benchmark a villa | Villas with a pool for four guests and a weekend stay. | [villa-benchmark.json](examples/villa-benchmark.json) | [Run it](https://apify.com/knagymate/traveloka-scraper) |
| Get prices in local currency | Hotels in Jakarta in rupiah, with labels in Indonesian. | [local-currency.json](examples/local-currency.json) | [Run it](https://apify.com/knagymate/traveloka-scraper) |

## FAQ

**What are the limits?** One destination per run. The Actor returns 100 properties by default; `maxItems` changes that. A search can return fewer if fewer places match.

**Which dates are used if I leave them empty?** A one-night stay seven days from the day of the run.

**Which currencies and languages are covered?** 24 currencies and 22 language and region versions.

**Why does a sort by review score start with places that have one review?** The site can list a place with a single perfect review first. Filter on `reviewCount` in your own code if you need well-reviewed places.

**Which formats can I export?** JSON, CSV, Excel, XML, HTML and RSS from Apify Console or the API, or CSV and Excel with `to_csv.py`.

**How fresh is the data?** Every run reads the site when it starts, so the results show what was public at that moment. Schedule the Actor in Apify Console to keep a dataset current. The sample file is a fixed snapshot.

**Am I allowed to use the data?** The Actor returns publicly visible data. You are responsible for complying with the terms of Traveloka and with the privacy laws that apply to you.

## Related Actors by the same author

- [Traveloka Reviews Scraper](https://apify.com/knagymate/traveloka-reviews-scraper): hotel and activity reviews from Traveloka, with original and translated text and business replies.
- [Agoda Hotel Scraper](https://apify.com/knagymate/fast-agoda-scraper): hotel prices, discounts and availability on Agoda for any city and travel dates.
- [EaseMyTrip Hotel Scraper](https://apify.com/knagymate/easemytrip-hotel-scraper): hotel prices, deals and availability on EaseMyTrip, with room type, meals and cancellation terms.
- [MyRealTrip Hotel Scraper](https://apify.com/knagymate/my-real-trip-hotels-scraper): accommodation prices, ratings and availability on MyRealTrip (마이리얼트립).
- [Trip.com & Ctrip Reviews Scraper](https://apify.com/knagymate/trip-com-reviews-scraper): hotel reviews from Trip.com and Ctrip (携程), with original and translated text and sub-ratings.

## License

The example code is available under the [MIT license](LICENSE). The license does not cover the sample data in `sample/` or the Apify Actor itself. Sample data is included only to show the output format.
