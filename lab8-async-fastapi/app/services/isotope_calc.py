import asyncio
import math
from typing import List, Dict, Tuple

async def calculate_single_isotope_async(item: Dict, time_elapsed: float) -> Dict:
    """Асинхронный расчет для одного изотопа (I/O-bound операция)"""
    # Имитация долгого расчета (ожидание внешнего API)
    await asyncio.sleep(2)
    
    # Расчет по формуле: A = A0 * (1/2)^(t/T)
    half_life = item["half_life"]
    initial_amount = item["initial_amount"]
    
    if half_life <= 0 or time_elapsed <= 0:
        remaining = initial_amount
    else:
        exponent = time_elapsed / half_life
        remaining = initial_amount * math.pow(0.5, exponent)
    
    remaining_rounded = round(remaining, 2)
    
    print(f"✅ Рассчитан изотоп {item['isotope_name']}: активность={remaining_rounded} Бк")
    
    return {
        "item_id": item["item_id"],
        "remaining_activity": remaining_rounded
    }

async def calculate_all_isotopes_async(items: List[Dict], time_elapsed: float) -> Tuple[List[Dict], float]:
    """Параллельный расчет всех изотопов"""
    print(f"🚀 Запуск параллельного расчета для {len(items)} изотопов...")
    
    # Создаем задачи для каждого изотопа
    tasks = []
    for item in items:
        task = calculate_single_isotope_async(item, time_elapsed)
        tasks.append(task)
    
    # Параллельный запуск всех задач
    results = await asyncio.gather(*tasks)
    
    # Общая активность
    total_activity = 0
    for result in results:
        total_activity += result["remaining_activity"]
    
    total_activity = round(total_activity, 2)
    print(f"📊 Суммарная активность: {total_activity} Бк")
    
    return results, total_activity