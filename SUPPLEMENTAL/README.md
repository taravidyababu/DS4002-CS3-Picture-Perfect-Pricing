# Supplemental Materials

Read the first two before you start. They are also the two printed sources in the hard-copy folder, and saved copies are in this folder:

- `01_explainer_google_musiq_blog.pdf`
- `02_article_uva_log_transformations.pdf`

The original pages are linked below.

## 1. Explainer: how a computer judges a photo (read first, ~10 min)

**J. Ke and F. Yang, "MUSIQ: Assessing Image Aesthetic and Technical Quality with Multi-scale Transformers," Google Research Blog, Oct. 20, 2022.**
https://research.google/blog/musiq-assessing-image-aesthetic-and-technical-quality-with-multi-scale-transformers/

Written by the people who built two of the three models that scored your photos. It shows example photos with high and low technical and aesthetic scores, so you'll have a feel for what a "+1 SD" photo looks like. You don't need to follow the model architecture section.

## 2. Technical article: reading coefficients when the outcome is logged (~10 min)

**UVA Library StatLab, "Interpreting Log Transformations in a Linear Model."**
https://data.library.virginia.edu/interpreting-log-transformations-in-a-linear-model/

From UVA's own StatLab. It explains why a coefficient β on a log-price model means about a 100 × (e^β − 1) % change in price, which is exactly what Part 6 of the notebook asks you to do. Focus on the case where **only the dependent variable** is log-transformed.

## Optional context

- **Airbnb Resource Center, "How to take great photos for your listing."** https://www.airbnb.com/resources/hosting-homes/a/how-to-take-great-photos-for-your-listing-687 What hosts are told about photos. Useful background for your memo.
- **Inside Airbnb, "Data Assumptions."** https://insideairbnb.com/data-assumptions/ How the listing data is collected, and its limits.
- **J. Wang, K. C. K. Chan, and C. C. Loy, "Exploring CLIP for assessing the look and feel of images," AAAI 2023.** https://arxiv.org/abs/2207.12396 The paper behind the CLIP-IQA score.
- **pyiqa (IQA-PyTorch) library.** https://github.com/chaofengc/IQA-PyTorch The toolbox used to compute all three scores; needed only for the optional `02_score_your_own_photo.py`.

## Glossary

See [glossary.md](glossary.md) for plain-language definitions of R², test set, standardization, HC3 standard errors and more.
