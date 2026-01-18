# run.py
import uvicorn
from app.config import settings

if __name__ == "__main__":
    print("🚀 Асинхронный сервис расчета изотопов запускается...")
    print(f"🌐 Порт: {settings.PORT}")
    print(f"🔗 Основной сервис: {settings.MAIN_SERVICE_URL}")
    
    uvicorn.run(
        "app.main:app",
        host="0.0.0.0",
        port=settings.PORT,
        reload=True
    )