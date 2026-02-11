import httpx
from typing import Optional
import logging

from app.core.config import settings

# Configuração de logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class ExternalAPIService:  
    def __init__(self):
        self.api_url = settings.EXTERNAL_API_URL
        self.timeout = 10.0
    
    async def get_birth_date(self) -> Optional[str]:
        try:
            async with httpx.AsyncClient(timeout=self.timeout) as client:
                logger.info(f"Consultando API externa: {self.api_url}")
                response = await client.get(self.api_url)
                
                response.raise_for_status()
                
                data = response.json()
                birth_date = data.get("birthDate")
                
                if birth_date:
                    logger.info(f"Data de nascimento obtida com sucesso: {birth_date}")
                    return birth_date
                else:
                    logger.warning("Campo 'birthDate' não encontrado na resposta da API")
                    return None
                    
        except httpx.TimeoutException:
            logger.error(f"Timeout ao consultar API externa após {self.timeout}s")
            return None
        
        except httpx.HTTPStatusError as e:
            logger.error(f"Erro HTTP ao consultar API externa: {e.response.status_code}")
            return None
        
        except httpx.RequestError as e:
            logger.error(f"Erro de conexão ao consultar API externa: {str(e)}")
            return None
        
        except Exception as e:
            logger.error(f"Erro inesperado ao consultar API externa: {str(e)}")
            return None


external_api_service = ExternalAPIService()