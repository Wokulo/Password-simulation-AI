from __future__ import annotations

import math
import string
from dataclasses import dataclass
from pathlib import Path


COMMON_MUTATIONS = [
    lambda w: w + "1",
    lambda w: w + "123",
    lambda w: w.capitalize(),
    lambda w: w + "!",
    lambda w: w.replace("a", "@").replace("o", "0"),
]


@dataclass
class SimulationResult:
    brute_force_attempts: int
    in_dictionary: bool
    in_hybrid: bool
    risk_level: str
    crack_time_bucket: str


def _charset_size(password: str) -> int:
    size = 0
    if any(c.islower() for c in password):
        size += 26
    if any(c.isupper() for c in password):
        size += 26
    if any(c.isdigit() for c in password):
        size += 10
    if any(c in string.punctuation for c in password):
        size += len(string.punctuation)
    return max(size, 1)


def estimate_bruteforce_attempts(password: str) -> int:
    if not password:
        return 1
    return int(math.pow(_charset_size(password), len(password)))


def _load_dictionary_words(path: Path) -> set[str]:
    if not path.exists():
        return set()
    return {line.strip().lower() for line in path.read_text(encoding="utf-8").splitlines() if line.strip()}


def simulate(password: str, dictionary_path: str) -> SimulationResult:
    pwd = password.strip()
    lower_pwd = pwd.lower()
    attempts = estimate_bruteforce_attempts(pwd)

    words = _load_dictionary_words(Path(dictionary_path))
    in_dictionary = lower_pwd in words

    hybrid_pool = set(words)
    for word in list(words):
        for mutate in COMMON_MUTATIONS:
            hybrid_pool.add(mutate(word).lower())

    in_hybrid = lower_pwd in hybrid_pool

    if in_dictionary or in_hybrid:
        risk_level = "high"
        crack_time_bucket = "seconds to minutes"
    elif attempts < 10_000_000:
        risk_level = "high"
        crack_time_bucket = "minutes to hours"
    elif attempts < 10_000_000_000:
        risk_level = "medium"
        crack_time_bucket = "hours to days"
    else:
        risk_level = "low"
        crack_time_bucket = "weeks+ (estimated)"

    return SimulationResult(
        brute_force_attempts=attempts,
        in_dictionary=in_dictionary,
        in_hybrid=in_hybrid,
        risk_level=risk_level,
        crack_time_bucket=crack_time_bucket,
    )
