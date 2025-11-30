from dotenv import load_dotenv
import os

load_dotenv()  # Load from .env file

class Settings:
    MONGO_URI: str = os.getenv("MONGO_URI")
    DB_NAME: str = os.getenv("DB_NAME")
    # SECRET_KEY: str = os.getenv("SECRET_KEY")

settings = Settings()
