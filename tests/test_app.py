  GNU nano 6.2                                                                                                    New Buffer *                                                                                                   from app import app

def test_home():
    client = app.test_client()
    res = client.get("/")
    assert res.status_code == 200
    assert b"Hello from App VM!" in res.data

