from fastapi import APIRouter, HTTPException
from typing import List
from ..models.schemas import EstudianteCreate, EstudianteResponse

router = APIRouter(prefix="/estudiantes", tags=["Estudiantes"])

# Base de datos simulada
estudiantes_db = []
estudiante_id_counter = 1

@router.post("/", response_model=EstudianteResponse, summary="Registrar nuevo estudiante")
async def crear_estudiante(estudiante: EstudianteCreate):
    """
    Registrar un nuevo estudiante en la academia.
    
    - **nombre**: Nombre completo del estudiante
    - **email**: Correo electrónico
    - **telefono**: Número de contacto
    - **fecha_nacimiento**: Fecha de nacimiento
    - **nivel**: Nivel musical (principiante, intermedio, avanzado)
    - **instrumento_principal**: Instrumento principal de estudio
    - **activo**: Estado del estudiante
    """
    global estudiante_id_counter
    
    nuevo_estudiante = {
        "id": estudiante_id_counter,
        **estudiante.dict(),
        "fecha_inscripcion": "2024-01-15T10:00:00"
    }
    
    estudiantes_db.append(nuevo_estudiante)
    estudiante_id_counter += 1
    
    return EstudianteResponse(**nuevo_estudiante)

@router.get("/", response_model=List[EstudianteResponse], summary="Listar estudiantes")
async def listar_estudiantes(activo: bool = None, nivel: str = None, instrumento: str = None):
    """
    Listar estudiantes con filtros opcionales.
    """
    estudiantes_filtrados = estudiantes_db
    
    if activo is not None:
        estudiantes_filtrados = [e for e in estudiantes_filtrados if e["activo"] == activo]
    
    if nivel:
        estudiantes_filtrados = [e for e in estudiantes_filtrados if e["nivel"] == nivel]
    
    if instrumento:
        estudiantes_filtrados = [e for e in estudiantes_filtrados if e["instrumento_principal"] == instrumento]
    
    return [EstudianteResponse(**estudiante) for estudiante in estudiantes_filtrados]

@router.get("/{estudiante_id}", response_model=EstudianteResponse, summary="Obtener estudiante por ID")
async def obtener_estudiante(estudiante_id: int):
    """
    Obtener información detallada de un estudiante.
    """
    estudiante = next((e for e in estudiantes_db if e["id"] == estudiante_id), None)
    if not estudiante:
        raise HTTPException(status_code=404, detail="Estudiante no encontrado")
    return EstudianteResponse(**estudiante)