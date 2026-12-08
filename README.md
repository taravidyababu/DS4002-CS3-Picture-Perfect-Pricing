# Picture Perfect Pricing: An Airbnb Photo Case Study

**Is a pretty photo worth the price?** In this case study you play a data analyst deciding whether a New York City rental company should pay $300 per listing for professional photos. You'll test whether the quality of an Airbnb listing's main photo predicts its nightly price, beyond what the listing offers, using real data and photo scores from AI image-quality models.

Built for 2nd-year UVA students. Expect about 4–6 hours of work.

**Repository:** https://github.com/taravidyababu/DS4002-CS3-Picture-Perfect-Pricing

## Start here

1. Read the mission: **[HOOK.pdf](HOOK.pdf)**
2. Read the requirements: **[RUBRIC.pdf](RUBRIC.pdf)** (what to submit and how it's evaluated)
3. Read the two short pieces in **[SUPPLEMENTAL/](SUPPLEMENTAL/)**
4. Open **[SCRIPTS/01_starter_analysis.ipynb](SCRIPTS/01_starter_analysis.ipynb)** in [Google Colab](https://colab.research.google.com) (File → Upload notebook), upload `DATA/nyc_airbnb_photo_scores.csv` with the folder icon on the left, and run the cells from top to bottom.

No installation is needed if you use Colab. To run locally instead: Python 3.10+, then `pip install pandas numpy matplotlib statsmodels jupyter`.

## What's in this repository

```
├── README.md                          This file
├── HOOK.pdf / HOOK.md                 One-page mission briefing
├── RUBRIC.pdf / RUBRIC.md             Task, deliverables and success criteria
├── LICENSE.md                         MIT license (code); data license below
├── DATA/
│   ├── README.md                      Data dictionary, source and license
│   ├── nyc_airbnb_photo_scores.csv    1,972 NYC listings with photo-quality scores
│   └── standardization_params.csv     Means/SDs used to standardize the scores
├── SCRIPTS/
│   ├── 01_starter_analysis.ipynb      Guided notebook with TODOs (start here)
│   └── 02_score_your_own_photo.py     Optional: score any photo with the same AI models
└── SUPPLEMENTAL/
    ├── README.md                      Reading list, with what to read first
    └── glossary.md                    Plain-language definitions of every technical term
```

## About the data

The listings come from **Inside Airbnb's** public New York City snapshot (September 2026), licensed under CC BY 4.0. We drew a sample balanced across boroughs, downloaded each listing's main photo, and scored it with three pretrained models through the `pyiqa` library: **MUSIQ** trained on KonIQ-10k (technical quality), **MUSIQ** trained on AVA (aesthetic quality), and **CLIP-IQA**. The photos themselves are copyrighted by their hosts and are **not** included; each row has a `picture_url` link if you want to look at one. Full details are in [DATA/README.md](DATA/README.md).

## Where this came from

This case study is adapted from a DS 4002 (Fall 2026) project at the University of Virginia by Group 10: Tara Vidyababu, Surya Vemulapalli and Trina Chowdhury. The full original project, including the photo download and scoring pipeline, is at https://github.com/Surya-Vemulapalli/DS4002-Project-3.

## References

[1] J. Ke, Q. Wang, Y. Wang, P. Milanfar, and F. Yang, "MUSIQ: Multi-scale image quality transformer," in *Proc. IEEE/CVF ICCV*, 2021, pp. 5148–5157.
[2] J. Wang, K. C. K. Chan, and C. C. Loy, "Exploring CLIP for assessing the look and feel of images," in *Proc. AAAI*, vol. 37, no. 2, 2023, pp. 2555–2563.
[3] Inside Airbnb, "New York City Airbnb listings data, September 2026," Housing Justice Data Lab, 2026. [Data set]. Available: https://insideairbnb.com/get-the-data/
