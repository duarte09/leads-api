from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    # MongoDB
    MONGODB_URL: str = "mongodb://localhost:27017"
    MONGODB_DB_NAME: str = "leads_db"
    
    # External API
    EXTERNAL_API_URL: str = "https://dummyjson.com/users/1"
    
    # Application
    APP_NAME: str = "Leads API"
    APP_VERSION: str = "1.0.0"
    
    class Config:
        env_file = ".env"
        case_sensitive = True


settings = Settings()


