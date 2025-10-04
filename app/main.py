from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .routers import aulas, profesores, estudiantes, horarios

app = FastAPI(
    title="Academia Musical SoundArt API",
    description="Sistema de gestión para academia musical - Programación de clases y horarios",
    version="1.0.0",
    contact={
        "name": "Academia Musical SoundArt",
        "email": "info@soundart.com",
    }
)

# Configuración CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Incluir routers
app.include_router(aulas.router, prefix="/api/v1", tags=["Aulas"])
app.include_router(profesores.router, prefix="/api/v1", tags=["Profesores"])
app.include_router(estudiantes.router, prefix="/api/v1", tags=["Estudiantes"])
app.include_router(horarios.router, prefix="/api/v1", tags=["Horarios"])

@app.get("/")
async def root():
    return {
        "message": "Bienvenido a Academia Musical SoundArt API",
        "version": "1.0.0",
        "documentacion": "/docs"
    }

@app.get("/health")
async def health_check():
    return {"status": "healthy", "service": "SoundArt API"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)