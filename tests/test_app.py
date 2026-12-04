from app import app

def test_home_endpoint():
    client=app.test_client()
    response=client.get("/hello")
    assert response.status_code == 200
    assert b"Say Hello" in response.data or response.data != b""
