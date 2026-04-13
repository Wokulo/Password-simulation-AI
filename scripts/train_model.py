import sys
from pathlib import Path

BASE = Path(__file__).resolve().parents[1]
if str(BASE) not in sys.path:
    sys.path.insert(0, str(BASE))

from src.dataset import build_dataset
from src.model import PasswordStrengthModel


def main() -> None:
    dataset_path = BASE / "data" / "sample_passwords.txt"
    model_path = BASE / "models" / "password_strength_model.json"

    dataset = build_dataset(str(dataset_path))
    model = PasswordStrengthModel()
    result = model.train(dataset)

    model_path.parent.mkdir(parents=True, exist_ok=True)
    model.save(str(model_path))

    print(f"Model trained. Accuracy: {result.accuracy:.4f}")
    print(result.report)


if __name__ == "__main__":
    main()
