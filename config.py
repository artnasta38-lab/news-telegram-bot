import os
from dataclasses import dataclass
from dotenv import load_dotenv

load_dotenv()

@dataclass
class Config:
    BOT_TOKEN: str = os.getenv("BOT_TOKEN")
    NEWS_API_KEY: str = os.getenv("NEWS_API_KEY")

config = Config()