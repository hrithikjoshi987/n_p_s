from pydantic_settings import BaseSettings, SettingsConfigDict
import os
import redis

# you can use this in .env file
class Settings(BaseSettings):
    
    # secrate key details
    SECRET_KEY:str
    ALGORITHM:str
    ACCESS_TOKEN_EXPIRE_MINUTES:int
    
    # SQL setup
    SQL_USERNAME:str
    SQL_PASSWORD:str
    SQL_SERVER:str
    SQL_PORT:str
    SQL_DATABASE_NAME:str

    # redis details
    REDIS_HOST: str
    REDIS_PORT: int
    REDIS_DB: int
    REDIS_PASSWORD: str


    # This is act like a veriable. If you want call function without () then this can help.
    @property
    def SQL_DATABASE_URL(self) -> str:        
        return f"mysql+pymysql://{self.SQL_USERNAME}:{self.SQL_PASSWORD}@{self.SQL_SERVER}:{self.SQL_PORT}/{self.SQL_DATABASE_NAME}"

    # Create a reusable connection pool
    @property
    def redis_database_pool(self) -> str:
        return redis.ConnectionPool(
            host=self.REDIS_HOST,
            port=self.REDIS_PORT,
            db=self.REDIS_DB,
            password=self.REDIS_PASSWORD,
            decode_responses=True,
        )
    
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

settings = Settings()





