import asyncio
import time
async def fetch_external_data():
    time.sleep(5) # BUG: Blocking call in async
    return {"data": "secure"}
async def handler():
    result = await fetch_external_data()
asyncio.run(handler())