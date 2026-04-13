from __future__ import annotations

import json
import math
import random
from dataclasses import dataclass
from typing import Dict, List

from src.feature_extractor import extract_features


FEATURE_COLUMNS = [
    "length",
    "uppercase_count",
    "lowercase_count",
    "digit_count",
    "symbol_count",
    "unique_char_ratio",
    "entropy_estimate",
    "has_sequence",
    "has_repeated_chunk",
]


@dataclass
class TrainResult:
    accuracy: float
    report: str


class PasswordStrengthModel:
    def __init__(self) -> None:
        self.centroids: Dict[str, List[float]] = {}
        self.classes: List[str] = []

    def _to_vector(self, password: str) -> List[float]:
        features = extract_features(password).to_dict()
        return [float(features[col]) for col in FEATURE_COLUMNS]

    def _distance(self, a: List[float], b: List[float]) -> float:
        return math.sqrt(sum((x - y) ** 2 for x, y in zip(a, b)))

    def train(self, dataset: List[Dict[str, str]]) -> TrainResult:
        random.seed(42)
        rows = dataset[:]
        random.shuffle(rows)
        split = max(1, int(len(rows) * 0.8))
        train_rows = rows[:split]
        test_rows = rows[split:] if split < len(rows) else rows[:]

        grouped: Dict[str, List[List[float]]] = {}
        for row in train_rows:
            grouped.setdefault(row["label"], []).append(self._to_vector(row["password"]))

        self.classes = sorted(grouped.keys())
        for label, vectors in grouped.items():
            self.centroids[label] = [
                sum(vector[i] for vector in vectors) / len(vectors) for i in range(len(FEATURE_COLUMNS))
            ]

        correct = 0
        for row in test_rows:
            pred = self.predict(row["password"])["label"]
            if pred == row["label"]:
                correct += 1

        accuracy = correct / len(test_rows) if test_rows else 0.0
        report = f"Classes: {', '.join(self.classes)} | Test samples: {len(test_rows)}"
        return TrainResult(accuracy=accuracy, report=report)

    def predict(self, password: str) -> Dict[str, object]:
        vector = self._to_vector(password)
        distances = {}
        for label in self.classes:
            dist = self._distance(vector, self.centroids[label]) + 1e-9
            distances[label] = dist

        inv = {label: 1.0 / dist for label, dist in distances.items()}
        total = sum(inv.values()) or 1.0
        probabilities = {label: score / total for label, score in inv.items()}
        label = max(probabilities, key=probabilities.get)
        return {"label": label, "probabilities": probabilities}

    def save(self, path: str) -> None:
        with open(path, "w", encoding="utf-8") as f:
            json.dump({"centroids": self.centroids, "classes": self.classes}, f, indent=2)

    def load(self, path: str) -> None:
        with open(path, "r", encoding="utf-8") as f:
            data = json.load(f)
        self.centroids = {k: [float(x) for x in v] for k, v in data["centroids"].items()}
        self.classes = list(data["classes"])
