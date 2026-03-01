import os
from dotenv import load_dotenv

load_dotenv()


class Config:

    # Groq
    GROQ_API_KEY = os.getenv("GROQ_API_KEY")
    GROQ_MODEL = os.getenv("GROQ_MODEL")

    # PostgreSQL
    DB_USERNAME = os.getenv("DB_USERNAME")
    DB_PASSWORD = os.getenv("DB_PASSWORD")
    DB_HOST = os.getenv("DB_HOST")
    DB_PORT = int(os.getenv("DB_PORT"))
    DB_NAME = os.getenv("DB_NAME")

    @staticmethod
    def validate():
        required = [
            Config.GROQ_API_KEY,
            Config.DB_USERNAME,
            Config.DB_PASSWORD,
            Config.DB_HOST,
            Config.DB_PORT,
            Config.DB_NAME,
        ]

        if any(v is None for v in required):
            raise ValueError("Missing environment variables. Check your .env file.")