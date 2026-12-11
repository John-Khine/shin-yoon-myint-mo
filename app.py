"""Shin Yoon Myint Mo Design Services: Flask website.

Run:
    pip install -r requirements.txt
    python app.py
Then open http://127.0.0.1:5000
"""
import csv
import re
import threading
from datetime import datetime
from pathlib import Path

from flask import Flask, jsonify, render_template, request

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
MESSAGES_FILE = DATA_DIR / "messages.csv"

SERVICES = {
    "Logo Design",
    "Brand Identity",
    "Print Design",
    "Packaging & Labels",
    "Social Media Design",
    "Illustration",
}
EMAIL_RE = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")
_write_lock = threading.Lock()

app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 64 * 1024  # reject oversized form posts


def _csv_safe(value: str) -> str:
    """Prevent spreadsheet formula injection when the CSV is opened in Excel."""
    return "'" + value if value[:1] in ("=", "+", "-", "@", "\t", "\r") else value


def save_message(name: str, email: str, service: str, message: str) -> None:
    DATA_DIR.mkdir(exist_ok=True)
    with _write_lock:
        new_file = not MESSAGES_FILE.exists()
        with MESSAGES_FILE.open("a", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            if new_file:
                writer.writerow(["received_at", "name", "email", "service", "message"])
            writer.writerow([
                datetime.now().isoformat(timespec="seconds"),
                _csv_safe(name), _csv_safe(email), service, _csv_safe(message),
            ])


@app.route("/")
def index():
    return render_template("index.html", year=datetime.now().year)


@app.post("/contact")
def contact():
    name = request.form.get("name", "").strip()
    email = request.form.get("email", "").strip()
    service = request.form.get("service", "").strip()
    message = request.form.get("message", "").strip()

    errors = []
    if not name or len(name) > 100:
        errors.append("name")
    if not EMAIL_RE.match(email) or len(email) > 150:
        errors.append("email")
    if service not in SERVICES:
        errors.append("service")
    if not message or len(message) > 3000:
        errors.append("message")

    if errors:
        return jsonify(ok=False, message="Please check: " + ", ".join(errors) + "."), 400

    save_message(name, email, service, message)
    return jsonify(ok=True, message="Thank you! We received your message and will reply soon.")


if __name__ == "__main__":
    app.run(debug=True)
