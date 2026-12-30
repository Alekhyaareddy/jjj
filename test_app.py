def test_home():
    client = app.test_client()
    response = client.get("/")
    assert response.status_code == 200
    assert b"Jenkins CI/CD Pipeline is Working now" in response.data

def test_about():
    client = app.test_client()
    response = client.get("/about")
    assert response.status_code == 200