# Case Study Rubric – Picture Perfect Pricing

**Case study:** Is a pretty photo worth the price? Airbnb photo quality and nightly price in NYC
**Audience:** 2nd-year UVA students
**Format:** Individual assignment
**Submission:** (1) a Jupyter notebook (.ipynb) and (2) a one-page memo (PDF)

## General Description

You will use regression to test whether the quality of an Airbnb listing's main photo predicts its nightly price, beyond what the listing offers (room type, size, location). You will then write a one-page memo to your manager, Dana, recommending whether Brownstone & Bloom should pay $300 per listing for professional photos.

## Preparatory Knowledge

- Intro statistics: linear regression, p-values, R² (e.g., STAT 2120 or similar)
- Basic Python with pandas (loading a CSV, filtering rows, making a plot)
- No machine learning or deep learning background needed: the photo scores are already computed.

## Why am I doing this?

Almost every data science job includes some version of Dana's question: *does this thing we could spend money on actually move the number we care about?* Answering it well takes three skills this case study practices. First, **controlling for the obvious** (a Manhattan apartment costs more regardless of its photo). Second, **testing honestly** (judging a model on data it hasn't seen). Third, **translating** (turning a coefficient into a sentence a manager can act on). You will also see that a result can be statistically significant and still too small to matter, which is one of the most useful lessons in applied statistics.

## What am I going to do?

1. **Read** the README, the MUSIQ blog post, and the UVA Library explainer on log transformations (in `SUPPLEMENTAL/`).
2. **Open** `SCRIPTS/01_starter_analysis.ipynb` in Google Colab and upload `DATA/nyc_airbnb_photo_scores.csv`.
3. **Explore** the data with at least two plots of your own.
4. **Decide your threshold before you model:** how big an improvement in test R² would make photos "worth it" to Dana? Write it down with one sentence of justification.
5. **Fit** the baseline model (provided) and a photo model that adds the three standardized photo scores, both on the training set.
6. **Compare** the models on the test set (test R² and ΔR²) and check your threshold.
7. **Interpret** each photo score as a percent change in price, and translate one into dollars for a typical listing.
8. **Write** a one-page memo to Dana with your recommendation.

## Tips for Success

- **Set your threshold first.** If you decide what counts as "big enough" after seeing the results, it's too easy to talk yourself into whatever you found.
- **Significant ≠ important.** A tiny p-value tells you an effect is probably real, not that it's large. Report both.
- **Write for Dana, not your professor.** Dana knows rentals, not statistics. Lead with the recommendation, then the evidence. One figure is worth a paragraph.
- **Be honest about limits.** This data shows association, not cause: hosts with pricier listings may simply buy better photos.
- **Stuck?** `SUPPLEMENTAL/glossary.md` defines every technical term used here.

## How will I know I have succeeded?

| Spec Category | Spec Details |
|---|---|
| **Formatting** | • Notebook (.ipynb) and memo (PDF) submitted<br>• Memo is one page, addressed to Dana, with your name and date<br>• Notebook runs from top to bottom without errors ("Restart & Run all") |
| **Exploration** | • At least two plots beyond the one provided, each with labeled axes<br>• One sentence under each plot stating what it shows |
| **Threshold** | • A ΔR² threshold stated *before* the modeling section<br>• One sentence explaining why that threshold matters for Dana's decision |
| **Modeling** | • Baseline model and photo model both fit on the training set only<br>• Photo model adds the three standardized scores (`z_musiq_koniq`, `z_musiq_ava`, `z_clipiqa`) |
| **Evaluation** | • Test-set R² reported for both models, plus ΔR²<br>• A clear statement of whether ΔR² met your threshold |
| **Interpretation** | • Each photo score's coefficient converted to a % change in price, with its p-value<br>• At least one effect translated into dollars per night for a typical listing (median ≈ $160)<br>• Plain-language explanation of what each score measures |
| **Memo to Dana** | • Recommendation in the first two sentences (yes, no, or "only if…")<br>• Key evidence: the R² comparison and the size of the photo effect<br>• One clear figure supporting the recommendation<br>• At least two limitations, including association vs. causation |
| **Stretch goal (optional)** | Pick one: photo score × borough interactions, a bootstrap 95% interval for ΔR², or scoring your own photo with `SCRIPTS/02_score_your_own_photo.py` |

## References

[1] J. Ke, Q. Wang, Y. Wang, P. Milanfar, and F. Yang, "MUSIQ: Multi-scale image quality transformer," in *Proc. IEEE/CVF Int. Conf. Comput. Vis. (ICCV)*, 2021, pp. 5148–5157.
[2] J. Wang, K. C. K. Chan, and C. C. Loy, "Exploring CLIP for assessing the look and feel of images," in *Proc. AAAI Conf. Artif. Intell.*, vol. 37, no. 2, 2023, pp. 2555–2563.
[3] Inside Airbnb, "New York City Airbnb listings data, September 2026," Housing Justice Data Lab, 2026. [Data set]. Available: https://insideairbnb.com/get-the-data/
[4] D. Wang and J. L. Nicolau, "Price determinants of sharing economy based accommodation rental: A study of listings from 33 cities on Airbnb.com," *Int. J. Hospitality Manage.*, vol. 62, pp. 120–131, 2017.

*This case study is adapted from a DS 4002 (Fall 2026) project by Group 10: Tara Vidyababu, Surya Vemulapalli and Trina Chowdhury. The rubric format follows the DS 4002 rubrics (Streifer & Palmer, 2020).*
