import httpx
from typing import List, Dict
from app.config import settings
from app.services.isotope_calc import calculate_all_isotopes_async

async def send_calculation_results_async(
    order_id: int,
    items: List[Dict],
    time_elapsed: float
) -> None:
    """Фоновая задача: расчет и отправка результатов"""
    print(f"📝 Начало расчета для заявки {order_id}")
    
    try:
        # 1. Асинхронный расчет
        results, total_activity = await calculate_all_isotopes_async(items, time_elapsed)
        
        # 2. Отправка в основной сервис
        print(f"🔗 Отправка результатов в основной сервис...")
        
        async with httpx.AsyncClient() as client:
            response = await client.post(
                settings.update_results_url,
                json={
                    "order_id": order_id,
                    "results": results,
                    "total_activity": total_activity,
                    "auth_key": settings.SECRET_KEY
                },
                timeout=30.0
            )
            
            if response.status_code == 200:
                print(f"✅ Результаты для заявки {order_id} успешно отправлены")
            else:
                print(f"❌ Ошибка: {response.status_code}")
                
    except Exception as e:
        print(f"❌ Ошибка в фоновой задаче: {e}")