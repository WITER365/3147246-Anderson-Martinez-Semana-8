def test_crear_horario(client, sample_horario):
    response = client.post("/api/v1/horarios/", json=sample_horario)
    assert response.status_code == 200
    data = response.json()
    assert data["aula_id"] == sample_horario["aula_id"]
    assert data["estado"] == "confirmada"

def test_verificar_disponibilidad(client):
    disponibilidad_data = {
        "aula_id": 1,
        "fecha": "2024-02-20",
        "duracion_minutos": 60
    }
    response = client.post("/api/v1/horarios/disponibilidad", json=disponibilidad_data)
    assert response.status_code == 200
    data = response.json()
    assert "disponible" in data
    assert "horarios_libres" in data

def test_listar_horarios(client):
    response = client.get("/api/v1/horarios/")
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)