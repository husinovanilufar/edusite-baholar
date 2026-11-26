# CI/CD uchun namuna ilova: talabalar baholarini hisoblovchi kichik veb-servis
import os
from flask import Flask, jsonify, request

app = Flask(__name__)
VERSION = os.environ.get("APP_VERSION", "dev")


def ortacha(baholar):
    """Baholar ro'yxatining o'rtacha qiymatini qaytaradi (2 xona aniqlikda)."""
    if not baholar:
        raise ValueError("Baholar ro'yxati bo'sh")
    for b in baholar:
        if not 0 <= b <= 100:
            raise ValueError(f"Noto'g'ri baho: {b}")
    return round(sum(baholar) / len(baholar), 2)


def daraja(ball):
    """100 ballik tizimni 5 ballik bahoga o'giradi."""
    if ball >= 86:
        return 5
    if ball >= 71:
        return 4
    if ball >= 55:
        return 3
    return 2


@app.get("/")
def index():
    return jsonify(xizmat="edusite-baholar", versiya=VERSION, holat="ishlayapti")


@app.get("/health")
def health():
    return jsonify(status="ok")


@app.post("/hisobla")
def hisobla():
    data = request.get_json(silent=True) or {}
    try:
        o = ortacha(data.get("baholar", []))
    except ValueError as e:
        return jsonify(xato=str(e)), 400
    return jsonify(ortacha=o, baho=daraja(o))


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
