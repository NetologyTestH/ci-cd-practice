import os

from flask import Flask, jsonify


app = Flask(__name__)


GAMES = [
    {"id": 1, "title": "Цивилизация VI", "genre": "Стратегия"},
    {"id": 2, "title": "Portal 2", "genre": "Головоломка"},
]


@app.route("/")
def index():
    return "Сервис каталога игр работает!"


@app.route("/health")
def health():
    return jsonify(status="ok")


@app.route("/games")
def games():
    return jsonify(GAMES)


@app.route("/games/<int:game_id>")
def game(game_id):
    game = next((g for g in GAMES if g["id"] == game_id), None)
    if game is None:
        return jsonify(error="not found"), 404
    return jsonify(game)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.getenv("PORT", "5000")))
