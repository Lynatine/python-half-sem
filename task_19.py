import asyncio
from common import SCALE

async def worker(number):
    print(number, "выполняется")
    try:
        await asyncio.sleep(10*SCALE)
        print(number, "завершена")
    except asyncio.CancelledError:
        print(number, "отменена")
        raise

async def main():
    tasks = []
    for i in range(1,6):
        tasks.append(asyncio.create_task(worker(i)))
        print(i, "создана")
    await asyncio.sleep(3*SCALE)
    for task in tasks[:2]:
        task.cancel()
    await asyncio.gather(*tasks, return_exceptions=True)
    for i,t in enumerate(tasks,1):
        print(i, "отменена" if t.cancelled() else "завершена")
    assert sum(t.cancelled() for t in tasks) == 2

if __name__ == "__main__":
    asyncio.run(main())
    print("cancel запрашивает отмену задачи; CancelledError возникает при точке ожидания.")
