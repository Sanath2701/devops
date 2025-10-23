import json
from app import app

def test_home():
    client = app.test_client()
    res = client.get('/')
    assert res.status_code == 200
    assert b"Healthcare" in res.data

def test_predict():
    client = app.test_client()
    payload = {"age": 60, "bp": 150}
    res = client.post('/predict', json=payload)
    data = json.loads(res.data)
    assert "prediction" in data
