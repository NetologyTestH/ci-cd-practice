import pytest


@pytest.fixture
def client():
    from app import app

    app.config["TESTING"] = True
    with app.test_client() as c:
        yield c


def test_index(client):
    r = client.get("/")
    assert r.status_code == 200
    assert "работает" in r.get_data(as_text=True)


def test_health(client):
    r = client.get("/health")
    assert r.status_code == 200
    assert r.get_json() == {"status": "ok"}


def test_games_list(client):
    r = client.get("/games")
    assert r.status_code == 200
    body = r.get_json()
    assert isinstance(body, list)
    assert len(body) == 2
    assert body[0]["title"] == "Цивилизация VI"


def test_single_game_by_id(client):
    games = client.get("/games").get_json()
    for g in games:
        r = client.get("/games/" + str(g["id"]))
        assert r.status_code == 200
        assert r.get_json() == g
