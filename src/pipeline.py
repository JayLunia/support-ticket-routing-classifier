
from __future__ import annotations

import argparse
from pathlib import Path

import pandas as pd
import yaml
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report


def load_config(path: str) -> dict:
    return yaml.safe_load(Path(path).read_text(encoding="utf-8"))


def run(config_path: str = "configs/default.yaml") -> None:
    load_config(config_path)
    data = pd.DataFrame({
        "text": ["urgent payment issue", "new resume python ml", "weekly newsletter", "critical server error"],
        "label": ["urgent", "match", "low", "urgent"],
    })
    vectorizer = TfidfVectorizer()
    x = vectorizer.fit_transform(data["text"])
    model = LogisticRegression().fit(x, data["label"])
    preds = model.predict(x)
    report = Path("reports")
    report.mkdir(exist_ok=True)
    (report / "classification_report.txt").write_text(classification_report(data["label"], preds), encoding="utf-8")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--config", default="configs/default.yaml")
    run(parser.parse_args().config)
