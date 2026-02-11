from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager

from app.core.config import settings
from app.api.routes import leads
from app.repositories.lead_repository import lead_repository


@asynccontextmanager
async def lifespan(app: FastAPI):
    await lead_repository.connect()
    print("Conectado ao MongoDB")
    
    yield
    
    await lead_repository.close()
    print("Conexão com MongoDB fechada")


app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    description="""
    API para gerenciamento de Leads com integração a serviços externos.
    
    ## Funcionalidades
    
    * **Criar Lead**: Cadastra um novo lead e busca automaticamente a data de nascimento
    * **Listar Leads**: Retorna todos os leads cadastrados
    * **Buscar Lead**: Consulta um lead específico pelo ID
    
    ## Tecnologias
    
    * FastAPI
    * MongoDB
    * Motor (driver async para MongoDB)
    * HTTPX (cliente HTTP async)
    """,
    lifespan=lifespan
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(leads.router)


@app.get("/", tags=["Health Check"])
async def root():
    return {
        "message": "Leads API is running!",
        "version": settings.APP_VERSION,
        "docs": "/docs"
    }


@app.get("/health", tags=["Health Check"])
async def health_check():
    return {
        "status": "healthy",
        "service": settings.APP_NAME,
        "version": settings.APP_VERSION
    }