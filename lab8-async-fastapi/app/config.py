import os
from dotenv import load_dotenv

load_dotenv()

class Settings:
    MAIN_SERVICE_URL = os.getenv("MAIN_SERVICE_URL", "http://web:8000")
    SECRET_KEY = os.getenv("SECRET_KEY", "SECRET_KEY_12345678")
    PORT = int(os.getenv("PORT", 8081))
    CALCULATION_DELAY = int(os.getenv("CALCULATION_DELAY", 8))
    
    @property
    def update_results_url(self) -> str:
        return f"{self.MAIN_SERVICE_URL}/api/update_calculation_results/"

settings = Settings()