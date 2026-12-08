"""
02_score_your_own_photo.py  (optional stretch goal)

PURPOSE
    Score any photo with the same three image-quality models used to build the
    case-study dataset, and convert the scores to the standardized (z) scale used
    in the regression models, so you can plug them into your model.

        musiq_koniq   technical quality (sharpness, noise, exposure), about 0-100
        musiq_ava     aesthetic appeal, about 1-10
        clipiqa       similarity to "good photo" vs. "bad photo" prompts, 0-1

USAGE (from the top-level repository folder)
    pip install pyiqa            # also installs PyTorch; the first run downloads ~0.5 GB of model weights
    python SCRIPTS/02_score_your_own_photo.py path/to/your_photo.jpg

    Works on CPU (a few seconds per photo). In Google Colab, run the two commands
    above in a cell, starting each with "!".

OUTPUT
    Prints the raw and standardized score for each model.

NOTES
    - Standardization uses the training-set means and SDs in DATA/standardization_params.csv,
      so your z-scores are on the same scale as the z_ columns in the dataset.
    - Scores are model estimates, not human ratings.
"""

import sys
from pathlib import Path

import pandas as pd
import pyiqa
import torch

# Which pyiqa metric produces each score column in the dataset
METRICS = {"musiq_koniq": "musiq", "musiq_ava": "musiq-ava", "clipiqa": "clipiqa"}

ROOT = Path(__file__).resolve().parents[1]
PARAMS = pd.read_csv(ROOT / "DATA" / "standardization_params.csv").set_index("score")


def main(photo_path: str) -> None:
    device = "cuda" if torch.cuda.is_available() else "cpu"
    print(f"Scoring {photo_path} on {device}...\n")
    for column, metric_name in METRICS.items():
        metric = pyiqa.create_metric(metric_name, device=device)   # downloads weights on first use
        raw = float(metric(photo_path))                             # pyiqa accepts a file path directly
        z = (raw - PARAMS.loc[column, "train_mean"]) / PARAMS.loc[column, "train_sd"]
        print(f"{column:12s}  raw = {raw:7.3f}   z = {z:+.2f}")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("Usage: python SCRIPTS/02_score_your_own_photo.py path/to/photo.jpg")
    main(sys.argv[1])
