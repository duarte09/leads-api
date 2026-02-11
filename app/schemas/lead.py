from typing import Optional
from pydantic import BaseModel, EmailStr, Field


class LeadCreate(BaseModel):
    name: str = Field(..., min_length=1, max_length=200, description="Nome completo do lead")
    email: EmailStr = Field(..., description="Email válido do lead")
    phone: str = Field(..., min_length=1, max_length=20, description="Telefone do lead")
    
    class Config:
        json_schema_extra = {
            "example": {
                "name": "João Silva",
                "email": "joao@example.com",
                "phone": "+55 11 98765-4321"
            }
        }


class LeadResponse(BaseModel):
    id: str = Field(..., description="ID único do lead")
    name: str
    email: str
    phone: str
    birth_date: Optional[str] = Field(None, description="Data de nascimento (YYYY-MM-DD)")
    
    class Config:
        json_schema_extra = {
            "example": {
                "id": "507f1f77bcf86cd799439011",
                "name": "João Silva",
                "email": "joao@example.com",
                "phone": "+55 11 98765-4321",
                "birth_date": "1998-02-05"
            }
        }


class LeadListResponse(BaseModel):
    leads: list[LeadResponse]
    total: int = Field(..., description="Total de leads cadastrados")
    
    class Config:
        json_schema_extra = {
            "example": {
                "leads": [
                    {
                        "id": "507f1f77bcf86cd799439011",
                        "name": "João Silva",
                        "email": "joao@example.com",
                        "phone": "+55 11 98765-4321",
                        "birth_date": "1998-02-05"
                    }
                ],
                "total": 1
            }
        }


