def sample_payload(**overrides):
    base = {
        "name": "Coffee",
        "description": "Arabica beans",
        "price": 19.9,
        "stock": 10,
    }
    base.update(overrides)
    return base


def test_health(client):
    r = client.get("/health")
    assert r.status_code == 200
    assert r.json() == {"status": "ok"}


def test_create_product(client):
    r = client.post("/products/", json=sample_payload())
    assert r.status_code == 201
    body = r.json()
    assert body["id"] > 0
    assert body["name"] == "Coffee"
    assert body["price"] == 19.9
    assert body["stock"] == 10


def test_create_product_invalid(client):
    r = client.post("/products/", json={"name": "", "price": -1})
    assert r.status_code == 422


def test_list_products(client):
    client.post("/products/", json=sample_payload(name="A"))
    client.post("/products/", json=sample_payload(name="B"))
    r = client.get("/products/")
    assert r.status_code == 200
    data = r.json()
    assert len(data) == 2
    names = {p["name"] for p in data}
    assert names == {"A", "B"}


def test_get_product(client):
    created = client.post("/products/", json=sample_payload()).json()
    r = client.get(f"/products/{created['id']}")
    assert r.status_code == 200
    assert r.json()["id"] == created["id"]


def test_get_product_not_found(client):
    r = client.get("/products/9999")
    assert r.status_code == 404
    assert r.json()["detail"] == "Product not found"


def test_update_product(client):
    created = client.post("/products/", json=sample_payload()).json()
    r = client.put(
        f"/products/{created['id']}",
        json={"price": 25.0, "stock": 5},
    )
    assert r.status_code == 200
    body = r.json()
    assert body["price"] == 25.0
    assert body["stock"] == 5
    assert body["name"] == "Coffee"


def test_update_product_not_found(client):
    r = client.put("/products/9999", json={"price": 1.0})
    assert r.status_code == 404


def test_delete_product(client):
    created = client.post("/products/", json=sample_payload()).json()
    r = client.delete(f"/products/{created['id']}")
    assert r.status_code == 204
    r2 = client.get(f"/products/{created['id']}")
    assert r2.status_code == 404


def test_delete_product_not_found(client):
    r = client.delete("/products/9999")
    assert r.status_code == 404
