from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    PROJECT_NAME: str = "SGM MVP - Gestão de Manutenção"
    # Configuração padrão para ambiente local de desenvolvimento. 
    # Em produção, estas variáveis devem vir do ambiente ou arquivo .env
    DATABASE_URL: str = "postgresql://postgres:postgres@localhost:5432/sgm_db"

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")

settings = Settings()
