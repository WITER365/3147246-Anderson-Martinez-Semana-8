def test_crear_aula(client, sample_aula):
    response = client.post("/api/v1/aulas/", json=sample_aula)
    assert response.status_code == 200
    data = response.json()
    assert data["nombre"] == sample_aula["nombre"]
    assert data["capacidad"] == sample_aula["capacidad"]
    assert "id" in data

def test_listar_aulas(client):
    response = client.get("/api/v1/aulas/")
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)

def test_obtener_aula_existente(client):
    response = client.get("/api/v1/aulas/1")
    assert response.status_code == 200
    data = response.json()
    assert "id" in data
    assert "nombre" in data

def test_obtener_aula_inexistente(client):
    response = client.get("/api/v1/aulas/999")
    assert response.status_code == 404