from dotenv import load_dotenv
import os

load_dotenv()

class Settings:
    BOT_NAME = os.getenv("BOT_NAME", "AsystentkaAI")
    DEBUG = os.getenv("DEBUG", "True") == "True"

settings = Settings()