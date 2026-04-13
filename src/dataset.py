from __future__ import annotations

from pathlib import Path
from typing import Dict, List

from src.feature_extractor import extract_features


def _heuristic_label(password: str) -> str:
    features = extract_features(password)
    score = 0

    if features.length >= 12:
        score += 2
    elif features.length >= 8:
        score += 1

    if features.uppercase_count > 0:
        score += 1
    if features.lowercase_count > 0:
        score += 1
    if features.digit_count > 0:
        score += 1
    if features.symbol_count > 0:
        score += 1
    if features.entropy_estimate > 55:
        score += 1
    if features.has_sequence:
        score -= 1
    if features.has_repeated_chunk:
        score -= 1

    if score <= 2:
        return "weak"
    if score <= 5:
        return "medium"
    return "strong"


def build_dataset(password_file: str) -> List[Dict[str, str]]:
    path = Path(password_file)
    passwords = [line.strip() for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]
    return [{"password": pwd, "label": _heuristic_label(pwd)} for pwd in passwords]
