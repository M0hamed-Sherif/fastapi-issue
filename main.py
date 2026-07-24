from fastapi import FastAPI
from app.routes.issues import router as issues_router
from middleware.timer import timing_middleware

app = FastAPI()

# إضافة الـ Middleware للـ app
app.middleware("http")(timing_middleware)

# تضمين الـ Router
app.include_router(issues_router)