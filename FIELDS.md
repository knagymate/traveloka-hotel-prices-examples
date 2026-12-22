# Output fields of the Traveloka Hotel Scraper

`a.b` is a nested field, `a[].b` is a field of every element in a list. Long examples are shortened.

| Field | Type | Description | Example |
|---|---|---|---|
| `propertyId` | string | Unique Traveloka property ID | `9000000001714` |
| `name` | string | Property name, in the selected language where Traveloka has a translation | `The Berkeley Hotel Pratunam` |
| `url` | string | Link to the property page on Traveloka, in the selected language | `https://www.traveloka.com/en-en/hotel/thailand/the-berkeley-…` |
| `propertyType` | string | Property type as shown on Traveloka (`Hotels`, `Villa`, `Resort`, ...), localized | `Hotels` |
| `image` | string | Main photo URL | `https://img.cnt.traveloka.com/tvlk/apr-asset/Ixf4aptF5N2Qdfm…` |
| `images` | array | All photo URLs from the search result card | `https://img.cnt.traveloka.com/tvlk/apr-asset/Ixf4aptF5N2Qdfm…` |
| `address` | object | `region` (city / area line) and `country` |  |
| `address.region` | string | City or area line | `Pratunam, Ratchathewi` |
| `address.country` | string | Country | `Thailand` |
| `location` | object | `latitude` and `longitude` |  |
| `location.latitude` | number | Latitude | `13.750155` |
| `location.longitude` | number | Longitude | `100.54174699999999` |
| `starRating` | number | Hotel star class (e.g. `4.5`); `null` when the property has none | `5.0` |
| `reviewScore` | number | Guest review score; `null` when there are no reviews yet | `8.9` |
| `maxReviewScore` | number | Maximum of the review scale (usually `10`) | `10.0` |
| `reviewCount` | integer | Number of guest reviews | `2022` |
| `reviewRatingText` | string | Rating label next to the score (`Excellent`, `Pleasant`, ...), localized | `Very Good` |
| `features` | array | Highlights shown on the card (e.g. `Outdoor pool`) | `Outdoor pool` |
| `pricePerRoomPerNight` | number | Cheapest price per room per night, taxes and fees included; `null` when sold out | `67.6` |
| `totalPrice` | number | Cheapest price for the whole stay and all rooms, taxes and fees included; `null` when sold out | `67.6` |
| `originalPricePerRoomPerNight` | number | Crossed-out price per room per night; `null` when there is no discount | `76.1` |
| `originalTotalPrice` | number | Crossed-out total price; `null` when there is no discount | `76.1` |
| `discountPercent` | number | Discount of `totalPrice` against `originalTotalPrice`, in percent | `11.2` |
| `taxesAndFees` | number | Taxes and fees shown separately in the total price (`0` when already included in the rate) | `10.16` |
| `priceCurrency` | string | Currency of all prices | `USD` |
| `freeCancellation` | boolean | `true` when at least one room can be cancelled for free | `true` |
| `payAtHotel` | boolean | `true` when a pay-at-property rate is available | `false` |
| `isSoldOut` | boolean | `true` when no room is available for your dates and guests | `false` |
| `destination` | string | The destination the search ran on | `Bangkok` |
| `checkIn` | string | Check-in date of the search, `YYYY-MM-DD` | `2027-03-18` |
| `checkOut` | string | Check-out date of the search, `YYYY-MM-DD` | `2027-03-19` |
| `nights` | integer | Number of nights | `1` |
| `rooms` | integer | Number of rooms searched | `1` |
| `adults` | integer | Number of adults searched | `2` |
| `children` | integer | Number of children searched | `0` |
| `scrapedAt` | string | Time of scraping, ISO 8601 UTC | `2026-12-22T17:43:12Z` |
