from fastapi import APIRouter, HTTPException, BackgroundTasks
from app.core.background import send_calculation_results_async

router = APIRouter(prefix="/api", tags=["calculation"])

@router.post("/calculate")
async def calculate_isotopes(data: dict, background_tasks: BackgroundTasks):
    """
    Запуск асинхронного расчета
    
    По методичке: сразу возвращаем ответ, расчет в фоне
    """
    if not data.get("order_id") or not data.get("items") or not data.get("time_elapsed"):
        raise HTTPException(status_code=400, detail="Invalid data")
    
    print(f"📨 Получен запрос на расчет заявки {data['order_id']}")
    print(f"📋 Изотопов: {len(data['items'])}, время: {data['time_elapsed']} лет")
    
    # Запускаем в фоновой задаче
    background_tasks.add_task(
        send_calculation_results_async,
        order_id=data["order_id"],
        items=data["items"],
        time_elapsed=data["time_elapsed"]
    )
    
    # Немедленный ответ
    return {
        "status": "accepted",
        "message": "Расчет активности запущен в асинхронном режиме",
        "order_id": data["order_id"],
        "estimated_time": 8,
        "items_count": len(data["items"])
    }

@router.get("/health")
async def health_check():
    """Health check эндпоинт"""
    from app.config import settings
    return {
        "status": "healthy",
        "service": "isotope-calculation-async",
        "version": "1.0.0",
        "main_service": settings.MAIN_SERVICE_URL
    }

@router.get("/info")
async def service_info():
    """Информация о сервисе"""
    from app.config import settings
    return {
        "name": "Isotope Calculation Async Service",
        "description": "Асинхронный сервис расчета радиоактивного распада",
        "version": "1.0.0",
        "endpoints": [
            "POST /api/calculate - Запуск расчета",
            "GET /api/health - Проверка здоровья",
            "GET /api/info - Информация о сервисе"
        ]
    }