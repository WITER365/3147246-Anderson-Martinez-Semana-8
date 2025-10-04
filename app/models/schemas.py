from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import datetime, time
from enum import Enum

class NivelEstudiante(str, Enum):
    PRINCIPIANTE = "principiante"
    INTERMEDIO = "intermedio"
    AVANZADO = "avanzado"

class EstadoReserva(str, Enum):
    CONFIRMADA = "confirmada"
    PENDIENTE = "pendiente"
    CANCELADA = "cancelada"

class Instrumento(str, Enum):
    PIANO = "piano"
    GUITARRA = "guitarra"
    VIOLIN = "violin"
    FLAUTA = "flauta"
    CANTO = "canto"
    BAJO = "bajo"
    BATTERIA = "bateria"

# Esquemas para Aulas
class AulaBase(BaseModel):
    nombre: str = Field(..., example="Sala de Piano 1")
    capacidad: int = Field(..., ge=1, le=20, example=5)
    instrumentos_disponibles: List[Instrumento] = Field(..., example=["piano", "guitarra"])
    equipamiento: List[str] = Field(..., example=["piano de cola", "atril", "sistema de audio"])
    activa: bool = Field(True, example=True)

class AulaCreate(AulaBase):
    pass

class AulaResponse(AulaBase):
    id: int
    fecha_creacion: datetime
    
    class Config:
        from_attributes = True

# Esquemas para Profesores
class ProfesorBase(BaseModel):
    nombre: str = Field(..., example="María González")
    email: str = Field(..., example="maria.gonzalez@soundart.com")
    telefono: str = Field(..., example="+573001234567")
    instrumentos: List[Instrumento] = Field(..., example=["piano", "canto"])
    experiencia_anios: int = Field(..., ge=1, example=5)
    activo: bool = Field(True, example=True)

class ProfesorCreate(ProfesorBase):
    pass

class ProfesorResponse(ProfesorBase):
    id: int
    fecha_contratacion: datetime
    
    class Config:
        from_attributes = True

# Esquemas para Estudiantes
class EstudianteBase(BaseModel):
    nombre: str = Field(..., example="Carlos Rodríguez")
    email: str = Field(..., example="carlos@email.com")
    telefono: str = Field(..., example="+573005678901")
    fecha_nacimiento: str = Field(..., example="2005-03-15")
    nivel: NivelEstudiante = Field(..., example="principiante")
    instrumento_principal: Instrumento = Field(..., example="guitarra")
    activo: bool = Field(True, example=True)

class EstudianteCreate(EstudianteBase):
    pass

class EstudianteResponse(EstudianteBase):
    id: int
    fecha_inscripcion: datetime
    
    class Config:
        from_attributes = True

# Esquemas para Horarios y Reservas
class HorarioBase(BaseModel):
    aula_id: int = Field(..., example=1)
    profesor_id: int = Field(..., example=1)
    estudiante_id: int = Field(..., example=1)
    fecha_clase: str = Field(..., example="2024-02-15")
    hora_inicio: str = Field(..., example="14:00")
    hora_fin: str = Field(..., example="15:00")
    instrumento: Instrumento = Field(..., example="piano")
    duracion_minutos: int = Field(..., ge=30, le=120, example=60)
    estado: EstadoReserva = Field(..., example="confirmada")
    notas: Optional[str] = Field(None, example="Traer partitura de Beethoven")

class HorarioCreate(HorarioBase):
    pass

class HorarioResponse(HorarioBase):
    id: int
    fecha_creacion: datetime
    
    class Config:
        from_attributes = True

class DisponibilidadRequest(BaseModel):
    aula_id: int = Field(..., example=1)
    fecha: str = Field(..., example="2024-02-15")
    duracion_minutos: int = Field(..., ge=30, le=120, example=60)

class DisponibilidadResponse(BaseModel):
    disponible: bool
    horarios_libres: List[str]
    mensaje: Optional[str] = None