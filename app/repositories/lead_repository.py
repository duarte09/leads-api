from typing import List, Optional
from motor.motor_asyncio import AsyncIOMotorClient, AsyncIOMotorDatabase
from bson import ObjectId

from app.core.config import settings
from app.models.lead import Lead


class LeadRepository:    
    def __init__(self):
        self.client: Optional[AsyncIOMotorClient] = None
        self.db: Optional[AsyncIOMotorDatabase] = None
        self.collection_name = "leads"
    
    async def connect(self):
        self.client = AsyncIOMotorClient(settings.MONGODB_URL)
        self.db = self.client[settings.MONGODB_DB_NAME]
    
    async def close(self):
        if self.client:
            self.client.close()
    
    def _get_collection(self):
        return self.db[self.collection_name]
    
    async def create(self, lead_data: dict) -> str:
        collection = self._get_collection()
        result = await collection.insert_one(lead_data)
        return str(result.inserted_id)
    
    async def find_by_id(self, lead_id: str) -> Optional[dict]:
        if not ObjectId.is_valid(lead_id):
            return None
        
        collection = self._get_collection()
        lead = await collection.find_one({"_id": ObjectId(lead_id)})
        
        if lead:
            lead["_id"] = str(lead["_id"])
        
        return lead
    
    async def find_all(self) -> List[dict]:
        collection = self._get_collection()
        cursor = collection.find({})
        leads = await cursor.to_list(length=None)
        
        for lead in leads:
            lead["_id"] = str(lead["_id"])
        
        return leads
    
    async def find_by_email(self, email: str) -> Optional[dict]:
        collection = self._get_collection()
        lead = await collection.find_one({"email": email})
        
        if lead:
            lead["_id"] = str(lead["_id"])
        
        return lead


lead_repository = LeadRepository()