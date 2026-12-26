import json
from pathlib import Path
from flask import Flask, render_template

app = Flask(__name__)
DATA_FILE = Path(__file__).resolve().parent / "birthday.json"


def load_birthday_data():
    default_data = {
        "person_name": "صديقي",
        "headline": "كل سنة وإنت طيب يا",
        "subtitle": "رسالة خاصة جدًا بتفتح بعد ما الختم يولّع بالشمعة.",
        "main_photo": "",
        "cards": [],
    }
    if not DATA_FILE.exists():
        return default_data
    with DATA_FILE.open("r", encoding="utf-8") as f:
        return json.load(f)


@app.route("/")
def birthday_profile():
    data = load_birthday_data()
    return render_template("index.html", data=data)


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)