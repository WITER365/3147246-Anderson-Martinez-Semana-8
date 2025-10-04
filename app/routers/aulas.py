from fastapi import APIRouter, HTTPException
from typing import List
from ..models.schemas import AulaCreate, AulaResponse

router = APIRouter(prefix="/aulas", tags=["Aulas"])

# Base de datos simulada
aulas_db = []
aula_id_counter = 1

@router.post("/", response_model=AulaResponse, summary="Crear nueva aula")
async def crear_aula(aula: AulaCreate):
    """
    Crear un nuevo aula en la academia musical.
    
    - **nombre**: Nombre identificador del aula
    - **capacidad**: Número máximo de estudiantes (1-20)
    - **instrumentos_disponibles**: Lista de instrumentos disponibles
    - **equipamiento**: Lista de equipos disponibles
    - **activa**: Estado del aula
    """
    global aula_id_counter
    
    nueva_aula = {
        "id": aula_id_counter,
        **aula.dict(),
        "fecha_creacion": "2024-01-15T10:00:00"  # En producción usar datetime.now()
    }
    
    aulas_db.append(nueva_aula)
    aula_id_counter += 1
    
    return AulaResponse(**nueva_aula)

@router.get("/", response_model=List[AulaResponse], summary="Listar todas las aulas")
async def listar_aulas(activa: bool = None):
    """
    Obtener lista de aulas con filtro opcional por estado activo.
    """
    if activa is not None:
        return [AulaResponse(**aula) for aula in aulas_db if aula["activa"] == activa]
    return [AulaResponse(**aula) for aula in aulas_db]

@router.get("/{aula_id}", response_model=AulaResponse, summary="Obtener aula por ID")
async def obtener_aula(aula_id: int):
    """
    Obtener información detallada de un aula específica.
    """
    aula = next((a for a in aulas_db if a["id"] == aula_id), None)
    if not aula:
        raise HTTPException(status_code=404, detail="Aula no encontrada")
    return AulaResponse(**aula)

@router.put("/{aula_id}", response_model=AulaResponse, summary="Actualizar aula")
async def actualizar_aula(aula_id: int, aula_update: AulaCreate):
    """
    Actualizar información de un aula existente.
    """
    aula_index = next((i for i, a in enumerate(aulas_db) if a["id"] == aula_id), None)
    if aula_index is None:
        raise HTTPException(status_code=404, detail="Aula no encontrada")
    
    aulas_db[aula_index].update(aula_update.dict())
    return AulaResponse(**aulas_db[aula_index])