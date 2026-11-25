from fastapi import FastAPI

from backend.app.routers.rotas_admin import router as admin_router
from backend.app.routers.rotas_clientes import router as clientes_router

app = FastAPI(title="API PE Webstandard")
app.include_router(clientes_router)
app.include_router(admin_router)