# Avtomatik testlar: GitHub Actions har bir push'da shularni ishga tushiradi
import pytest
from app.main import app, ortacha, daraja


@pytest.fixture
def client():
    app.config["TESTING"] = True
    return app.test_client()


def test_ortacha_oddiy():
    assert ortacha([80, 90, 100]) == 90


def test_ortacha_kasr():
    assert ortacha([70, 75]) == 72.5


def test_ortacha_bosh_royxat():
    with pytest.raises(ValueError):
        ortacha([])


def test_ortacha_notogri_baho():
    with pytest.raises(ValueError):
        ortacha([50, 120])


@pytest.mark.parametrize("ball,kutilgan", [(95, 5), (86, 5), (80, 4), (71, 4), (60, 3), (40, 2)])
def test_daraja(ball, kutilgan):
    assert daraja(ball) == kutilgan


def test_health(client):
    r = client.get("/health")
    assert r.status_code == 200
    assert r.get_json() == {"status": "ok"}


def test_hisobla_api(client):
    r = client.post("/hisobla", json={"baholar": [90, 85, 88]})
    assert r.status_code == 200
    assert r.get_json() == {"ortacha": 87.67, "baho": 5}


def test_hisobla_xato(client):
    r = client.post("/hisobla", json={"baholar": []})
    assert r.status_code == 400
