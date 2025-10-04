from fastapi import APIRouter, HTTPException
from typing import List
from ..models.schemas import (
    HorarioCreate, 
    HorarioResponse, 
    DisponibilidadRequest, 
    DisponibilidadResponse
)

router = APIRouter(prefix="/horarios", tags=["Horarios"])

# Base de datos simulada
horarios_db = []
horario_id_counter = 1

@router.post("/", response_model=HorarioResponse, summary="Crear nueva reserva de horario")
async def crear_horario(horario: HorarioCreate):
    """
    Crear una nueva reserva de horario para clase musical.
    
    - **aula_id**: ID del aula asignada
    - **profesor_id**: ID del profesor asignado
    - **estudiante_id**: ID del estudiante
    - **fecha_clase**: Fecha de la clase (YYYY-MM-DD)
    - **hora_inicio**: Hora de inicio (HH:MM)
    - **hora_fin**: Hora de fin (HH:MM)
    - **instrumento**: Instrumento de la clase
    - **duracion_minutos**: Duración en minutos (30-120)
    - **estado**: Estado de la reserva
    - **notas**: Notas adicionales opcionales
    """
    global horario_id_counter
    
    # Verificar disponibilidad básica
    conflicto = next(
        (h for h in horarios_db 
         if h["aula_id"] == horario.aula_id 
         and h["fecha_clase"] == horario.fecha_clase
         and h["hora_inicio"] == horario.hora_inicio),
        None
    )
    
    if conflicto:
        raise HTTPException(
            status_code=409, 
            detail="El aula ya está reservada para ese horario"
        )
    
    nuevo_horario = {
        "id": horario_id_counter,
        **horario.dict(),
        "fecha_creacion": "2024-01-15T10:00:00"
    }
    
    horarios_db.append(nuevo_horario)
    horario_id_counter += 1
    
    return HorarioResponse(**nuevo_horario)

@router.post("/disponibilidad", response_model=DisponibilidadResponse, summary="Verificar disponibilidad")
async def verificar_disponibilidad(disponibilidad: DisponibilidadRequest):
    """
    Verificar disponibilidad de un aula en fecha y horario específicos.
    """
    # Horarios ocupados para el aula en la fecha específica
    horarios_ocupados = [
        h for h in horarios_db 
        if h["aula_id"] == disponibilidad.aula_id 
        and h["fecha_clase"] == disponibilidad.fecha
    ]
    
    # Generar horarios libres (simulación)
    horarios_libres = [
        "09:00", "10:00", "11:00", "14:00", "15:00", "16:00", "17:00"
    ]
    
    # Filtrar horarios ocupados
    for horario in horarios_ocupados:
        if horario["hora_inicio"] in horarios_libres:
            horarios_libres.remove(horario["hora_inicio"])
    
    disponible = len(horarios_libres) > 0
    
    return DisponibilidadResponse(
        disponible=disponible,
        horarios_libres=horarios_libres,
        mensaje="Disponible" if disponible else "No hay horarios disponibles"
    )

@router.get("/", response_model=List[HorarioResponse], summary="Listar horarios")
async def listar_horarios(
    aula_id: int = None, 
    profesor_id: int = None, 
    estudiante_id: int = None,
    fecha: str = None
):
    """
    Listar horarios con filtros opcionales.
    """
    horarios_filtrados = horarios_db
    
    if aula_id:
        horarios_filtrados = [h for h in horarios_filtrados if h["aula_id"] == aula_id]
    
    if profesor_id:
        horarios_filtrados = [h for h in horarios_filtrados if h["profesor_id"] == profesor_id]
    
    if estudiante_id:
        horarios_filtrados = [h for h in horarios_filtrados if h["estudiante_id"] == estudiante_id]
    
    if fecha:
        horarios_filtrados = [h for h in horarios_filtrados if h["fecha_clase"] == fecha]
    
    return [HorarioResponse(**horario) for horario in horarios_filtrados]

@router.get("/{horario_id}", response_model=HorarioResponse, summary="Obtener horario por ID")
async def obtener_horario(horario_id: int):
    """
    Obtener información detallada de un horario específico.
    """
    horario = next((h for h in horarios_db if h["id"] == horario_id), None)
    if not horario:
        raise HTTPException(status_code=404, detail="Horario no encontrado")
    return HorarioResponse(**horario)