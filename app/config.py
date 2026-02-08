import os
from dotenv import load_dotenv

load_dotenv()  # read .env file automatically

DATABASE_URL = os.getenv("DATABASE_URL")
