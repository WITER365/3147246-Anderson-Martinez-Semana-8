from fastapi import APIRouter, HTTPException
from typing import List
from ..models.schemas import ProfesorCreate, ProfesorResponse

router = APIRouter(prefix="/profesores", tags=["Profesores"])

# Base de datos simulada
profesores_db = []
profesor_id_counter = 1

@router.post("/", response_model=ProfesorResponse, summary="Registrar nuevo profesor")
async def crear_profesor(profesor: ProfesorCreate):
    """
    Registrar un nuevo profesor en la academia.
    
    - **nombre**: Nombre completo del profesor
    - **email**: Correo electrónico
    - **telefono**: Número de contacto
    - **instrumentos**: Instrumentos que enseña
    - **experiencia_anios**: Años de experiencia
    - **activo**: Estado del profesor
    """
    global profesor_id_counter
    
    nuevo_profesor = {
        "id": profesor_id_counter,
        **profesor.dict(),
        "fecha_contratacion": "2024-01-15T10:00:00"
    }
    
    profesores_db.append(nuevo_profesor)
    profesor_id_counter += 1
    
    return ProfesorResponse(**nuevo_profesor)

@router.get("/", response_model=List[ProfesorResponse], summary="Listar profesores")
async def listar_profesores(activo: bool = None, instrumento: str = None):
    """
    Listar profesores con filtros opcionales por estado e instrumento.
    """
    profesores_filtrados = profesores_db
    
    if activo is not None:
        profesores_filtrados = [p for p in profesores_filtrados if p["activo"] == activo]
    
    if instrumento:
        profesores_filtrados = [p for p in profesores_filtrados if instrumento in p["instrumentos"]]
    
    return [ProfesorResponse(**profesor) for profesor in profesores_filtrados]

@router.get("/{profesor_id}", response_model=ProfesorResponse, summary="Obtener profesor por ID")
async def obtener_profesor(profesor_id: int):
    """
    Obtener información detallada de un profesor.
    """
    profesor = next((p for p in profesores_db if p["id"] == profesor_id), None)
    if not profesor:
        raise HTTPException(status_code=404, detail="Profesor no encontrado")
    return ProfesorResponse(**profesor)