"""
Aplicación principal FastAPI
API de Dislicores para gestión de comunicaciones (llamadas, campañas, contactos, scripts)
"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.config import settings

# Importar routers
from app.api import calls, campaigns, contacts, contact_lists, scripts

# Crear aplicación FastAPI
app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    description="API de Dislicores para gestión de comunicaciones con clientes",
    docs_url="/docs",
    redoc_url="/redoc"
)

# Configurar CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost",
        "http://localhost:80",
        "https://dislicores.systemgroupglobal.com",
        "*"  # Permitir todos en desarrollo, en producción usar solo dominios específicos
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Incluir routers
app.include_router(calls.router)
app.include_router(campaigns.router)
app.include_router(contacts.router)
app.include_router(contact_lists.router)
app.include_router(scripts.router)


@app.get("/")
async def root():
    """Endpoint raíz con información de la API"""
    return {
        "message": "Dislicores Communication API",
        "company": "Dislicores",
        "version": settings.APP_VERSION,
        "docs": "/docs",
        "redoc": "/redoc"
    }


@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "service": settings.APP_NAME,
        "company": "Dislicores",
        "version": settings.APP_VERSION
    }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=True
    ) 
