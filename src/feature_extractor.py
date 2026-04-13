import math
import re
from dataclasses import dataclass
from typing import Dict


SEQUENCE_PATTERNS = [
    "12345",
    "qwerty",
    "abcdef",
    "password",
]


@dataclass
class PasswordFeatures:
    length: int
    uppercase_count: int
    lowercase_count: int
    digit_count: int
    symbol_count: int
    unique_char_ratio: float
    entropy_estimate: float
    has_sequence: int
    has_repeated_chunk: int

    def to_dict(self) -> Dict[str, float]:
        return {
            "length": self.length,
            "uppercase_count": self.uppercase_count,
            "lowercase_count": self.lowercase_count,
            "digit_count": self.digit_count,
            "symbol_count": self.symbol_count,
            "unique_char_ratio": self.unique_char_ratio,
            "entropy_estimate": self.entropy_estimate,
            "has_sequence": self.has_sequence,
            "has_repeated_chunk": self.has_repeated_chunk,
        }


def _estimate_charset_size(password: str) -> int:
    size = 0
    if re.search(r"[a-z]", password):
        size += 26
    if re.search(r"[A-Z]", password):
        size += 26
    if re.search(r"[0-9]", password):
        size += 10
    if re.search(r"[^A-Za-z0-9]", password):
        size += 32
    return max(size, 1)


def _has_sequence(password: str) -> int:
    lower = password.lower()
    return int(any(pattern in lower for pattern in SEQUENCE_PATTERNS))


def _has_repeated_chunk(password: str) -> int:
    # Detect basic repeated chunks such as "abcabc" or "1111".
    for chunk_size in range(1, max(2, len(password) // 2 + 1)):
        if len(password) % chunk_size != 0:
            continue
        chunk = password[:chunk_size]
        if chunk * (len(password) // chunk_size) == password:
            return 1
    return 0


def extract_features(password: str) -> PasswordFeatures:
    length = len(password)
    uppercase_count = sum(1 for c in password if c.isupper())
    lowercase_count = sum(1 for c in password if c.islower())
    digit_count = sum(1 for c in password if c.isdigit())
    symbol_count = sum(1 for c in password if not c.isalnum())
    unique_char_ratio = (len(set(password)) / length) if length else 0.0

    charset_size = _estimate_charset_size(password)
    entropy_estimate = length * math.log2(charset_size) if length else 0.0

    return PasswordFeatures(
        length=length,
        uppercase_count=uppercase_count,
        lowercase_count=lowercase_count,
        digit_count=digit_count,
        symbol_count=symbol_count,
        unique_char_ratio=unique_char_ratio,
        entropy_estimate=entropy_estimate,
        has_sequence=_has_sequence(password),
        has_repeated_chunk=_has_repeated_chunk(password),
    )
