import pytest
from fastapi.testclient import TestClient
from app.main import app

@pytest.fixture
def client():
    return TestClient(app)

@pytest.fixture
def sample_aula():
    return {
        "nombre": "Sala de Pruebas",
        "capacidad": 6,
        "instrumentos_disponibles": ["piano", "guitarra"],
        "equipamiento": ["piano eléctrico", "atril", "amplificador"],
        "activa": True
    }

@pytest.fixture
def sample_profesor():
    return {
        "nombre": "Profesor Test",
        "email": "profesor.test@soundart.com",
        "telefono": "+573001111111",
        "instrumentos": ["piano", "canto"],
        "experiencia_anios": 8,
        "activo": True
    }

@pytest.fixture
def sample_estudiante():
    return {
        "nombre": "Estudiante Test",
        "email": "estudiante.test@email.com",
        "telefono": "+573002222222",
        "fecha_nacimiento": "2008-05-20",
        "nivel": "principiante",
        "instrumento_principal": "guitarra",
        "activo": True
    }

@pytest.fixture
def sample_horario():
    return {
        "aula_id": 1,
        "profesor_id": 1,
        "estudiante_id": 1,
        "fecha_clase": "2024-02-20",
        "hora_inicio": "15:00",
        "hora_fin": "16:00",
        "instrumento": "piano",
        "duracion_minutos": 60,
        "estado": "confirmada",
        "notas": "Clase de prueba"
    }