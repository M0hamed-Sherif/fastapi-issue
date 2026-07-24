import time
from fastapi import Request


async def timing_middleware(request: Request, call_next):
    start_time = time.perf_counter()  # تعديل pref إلى perf
    response = await call_next(request)
    pr = time.perf_counter() - start_time  # تعديل pref إلى perf
    response.headers["X-Process-Time"] = f"{pr:.4f}s"
    return response