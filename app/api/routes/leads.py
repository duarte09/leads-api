from fastapi import APIRouter, status
from typing import List

from app.schemas.lead import LeadCreate, LeadResponse, LeadListResponse
from app.services.lead_service import lead_service

router = APIRouter(
    prefix="/leads",
    tags=["Leads"]
)


@router.post(
    "",
    response_model=LeadResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Criar novo lead",
    description="""
    Cria um novo lead no sistema.
    
    Durante o cadastro, o sistema consulta automaticamente uma API externa
    para obter a data de nascimento do lead. Em caso de falha na consulta,
    o lead é criado com birth_date = null.
    
    **Validações:**
    - Email deve ser válido e único
    - Nome, email e telefone são obrigatórios
    """
)
async def create_lead(lead_data: LeadCreate) -> LeadResponse:
    return await lead_service.create_lead(lead_data)


@router.get(
    "",
    response_model=LeadListResponse,
    status_code=status.HTTP_200_OK,
    summary="Listar todos os leads",
    description="Retorna a lista completa de leads cadastrados no sistema."
)
async def list_leads() -> LeadListResponse:
    return await lead_service.get_all_leads()


@router.get(
    "/{lead_id}",
    response_model=LeadResponse,
    status_code=status.HTTP_200_OK,
    summary="Buscar lead por ID",
    description="Retorna os detalhes de um lead específico pelo seu ID."
)
async def get_lead(lead_id: str) -> LeadResponse:
    return await lead_service.get_lead_by_id(lead_id)