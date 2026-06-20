import os

from dotenv import load_dotenv

load_dotenv()


class Settings:

    DATABASE_URL = os.getenv("DATABASE_URL")

    MEGA_EMAIL = os.getenv("MEGA_EMAIL")

    MEGA_PASSWORD = os.getenv("MEGA_PASSWORD")


settings = Settings()