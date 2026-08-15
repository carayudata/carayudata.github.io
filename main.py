import os
from dotenv import load_dotenv

load_dotenv(".env")

api_key = os.getenv("API_KEY")
db_url = os.getenv("DATABASE_URL")

# Check that the variables were loaded without revealing their values
print("API key loaded:", api_key is not None)
print("Database URL loaded:", db_url is not None)