from typing import List, Optional
from datetime import datetime
import logging

from app.schemas.lead import LeadCreate, LeadResponse, LeadListResponse
from app.repositories.lead_repository import lead_repository
from app.services.external_api_service import external_api_service
from fastapi import HTTPException, status

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class LeadService:
    
    def __init__(self):
        self.repository = lead_repository
        self.external_api = external_api_service
    
    async def create_lead(self, lead_data: LeadCreate) -> LeadResponse:
        existing_lead = await self.repository.find_by_email(lead_data.email)
        if existing_lead:
            logger.warning(f"Tentativa de cadastro com email duplicado: {lead_data.email}")
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Email {lead_data.email} já está cadastrado"
            )
        
        logger.info(f"Buscando birth_date para novo lead: {lead_data.email}")
        birth_date = await self.external_api.get_birth_date()
        
        if birth_date is None:
            logger.warning("Não foi possível obter birth_date da API externa. Criando lead sem data de nascimento.")
        
        lead_dict = {
            "name": lead_data.name,
            "email": lead_data.email,
            "phone": lead_data.phone,
            "birth_date": birth_date,
            "created_at": datetime.utcnow(),
            "updated_at": datetime.utcnow()
        }
        
        lead_id = await self.repository.create(lead_dict)
        logger.info(f"Lead criado com sucesso. ID: {lead_id}")
        
        return LeadResponse(
            id=lead_id,
            name=lead_data.name,
            email=lead_data.email,
            phone=lead_data.phone,
            birth_date=birth_date
        )
    
    async def get_lead_by_id(self, lead_id: str) -> LeadResponse:
        lead = await self.repository.find_by_id(lead_id)
        
        if not lead:
            logger.warning(f"Lead não encontrado: {lead_id}")
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Lead com ID {lead_id} não encontrado"
            )
        
        return LeadResponse(
            id=lead["_id"],
            name=lead["name"],
            email=lead["email"],
            phone=lead["phone"],
            birth_date=lead.get("birth_date")
        )
    
    async def get_all_leads(self) -> LeadListResponse:
        leads = await self.repository.find_all()
        
        lead_responses = [
            LeadResponse(
                id=lead["_id"],
                name=lead["name"],
                email=lead["email"],
                phone=lead["phone"],
                birth_date=lead.get("birth_date")
            )
            for lead in leads
        ]
        
        return LeadListResponse(
            leads=lead_responses,
            total=len(lead_responses)
        )


lead_service = LeadService()