# Data

## `nyc_airbnb_photo_scores.csv`

1,972 New York City Airbnb listings (one row per listing, 24 columns). Each listing's main photo has been scored by three image-quality models.

**How it was built.** From Inside Airbnb's NYC snapshot (29,918 listings, scraped September 14–15, 2026), we kept entire homes and private rooms with a price, bedrooms, bathrooms and minimum-stay value; kept one random listing per host; and sampled 500 listings from each of four borough groups (Manhattan, Brooklyn, Queens, and Bronx + Staten Island combined). 28 listings whose photos no longer existed were dropped. The listings were then split at random (seed 42) into 80% training and 20% test rows. The full pipeline is at https://github.com/Surya-Vemulapalli/DS4002-Project-3.

| Column | Description | Notes / caveats |
|---|---|---|
| `id` | Airbnb listing ID | Read as text: long IDs get rounded in Excel |
| `split` | `train` (1,578) or `test` (394) | Fit on train, evaluate on test |
| `price` | Nightly price, USD | From a quoted 30-night stay; $29–$11,029 (median $160) |
| `log_price` | Natural log of `price` | **The outcome to model** |
| `room_type` | Entire home/apt or Private room | |
| `private_room` | 1 = Private room | Baseline: entire home |
| `bedrooms` | Number of bedrooms | 0 = studio; for private rooms this may count the whole home |
| `bathrooms` | Number of bathrooms | Parsed from text; half-baths = 0.5 |
| `shared_bath` | 1 = bathroom is shared | |
| `accommodates` | Maximum guests | Entered by the host |
| `borough` | Borough | Locations are blurred up to 150 m by Airbnb |
| `borough_group` | Sampling group (Bronx + Staten Island combined) | ~490 listings each |
| `brooklyn`, `queens`, `bronx_si` | Borough dummies | Baseline: Manhattan |
| `minimum_nights` | Minimum stay | |
| `min30` | 1 = minimum stay of 30+ nights | 77% of listings; reflects NYC short-term rental rules |
| `musiq_koniq` | Technical quality of the main photo (MUSIQ, KonIQ-10k) | About 0–100; model estimate, not a human rating |
| `musiq_ava` | Aesthetic quality (MUSIQ, AVA) | About 1–10; aesthetics are subjective |
| `clipiqa` | CLIP-IQA quality score | 0–1; compares the photo to "good" vs. "bad" photo prompts |
| `z_musiq_koniq`, `z_musiq_ava`, `z_clipiqa` | Standardized scores (training mean 0, SD 1) | **Use these in your models** |
| `picture_url` | Link to the main photo on Airbnb's servers | Photos are copyrighted; view only, don't redistribute |

## `standardization_params.csv`

The training-set mean and standard deviation used to create the `z_` columns. `SCRIPTS/02_score_your_own_photo.py` uses them to put a new photo's scores on the same scale.

## Things to keep in mind

- **Borough-balanced sample.** The outer boroughs are over-represented compared with NYC as a whole (by design, so each borough has enough listings). Always control for borough.
- **Monthly-stay prices.** `price` is the nightly rate for a 30-night stay, not a weekend rate.
- **Bookable listings only.** Listings with no open dates have no price and are not included.

## License

The listing data comes from Inside Airbnb and is licensed under **CC BY 4.0**: you may use and adapt it with credit to Inside Airbnb. Please cite: Inside Airbnb, "New York City Airbnb listings data, September 2026," Housing Justice Data Lab, 2026. [Data set]. Available: https://insideairbnb.com/get-the-data/. Inside Airbnb asks users not to republish its raw data, so this folder contains only a small derived sample. Listing photos are copyrighted by their hosts and are not included.
