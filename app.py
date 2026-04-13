from pathlib import Path

from flask import Flask, render_template, request

from src.model import PasswordStrengthModel
from src.simulator import simulate


BASE_DIR = Path(__file__).resolve().parent
MODEL_PATH = BASE_DIR / "models" / "password_strength_model.json"
DICTIONARY_PATH = BASE_DIR / "data" / "dictionary_words.txt"

app = Flask(__name__)
model = PasswordStrengthModel()
if MODEL_PATH.exists():
    model.load(str(MODEL_PATH))


@app.route("/", methods=["GET", "POST"])
def index():
    result = None
    password = ""

    if request.method == "POST":
        password = request.form.get("password", "")
        if password and MODEL_PATH.exists():
            ml_output = model.predict(password)
            sim_output = simulate(password, str(DICTIONARY_PATH))
            result = {
                "strength_label": ml_output["label"],
                "probabilities": ml_output["probabilities"],
                "risk_level": sim_output.risk_level,
                "crack_time_bucket": sim_output.crack_time_bucket,
                "dictionary_match": sim_output.in_dictionary,
                "hybrid_match": sim_output.in_hybrid,
                "bruteforce_attempts": sim_output.brute_force_attempts,
            }

    return render_template("index.html", result=result, password=password, model_ready=MODEL_PATH.exists())


if __name__ == "__main__":
    app.run(debug=True)
