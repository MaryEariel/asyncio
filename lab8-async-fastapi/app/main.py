from fastapi import FastAPI
from app.api.endpoints import router
from app.config import settings

app = FastAPI(title="Async Isotope Calculation Service")

app.include_router(router)

@app.get("/")
async def root():
    return {"message": "Async Isotope Calculation Service is running"}

if __name__ == "__main__":
    import uvicorn
    
    print("🚀 Асинхронный сервис расчета изотопов запускается...")
    print(f"🌐 Порт: {settings.PORT}")
    print(f"🔗 Основной сервис: {settings.MAIN_SERVICE_URL}")
    
    uvicorn.run(
        app,
        host="0.0.0.0",
        port=settings.PORT,
        reload=True
    )