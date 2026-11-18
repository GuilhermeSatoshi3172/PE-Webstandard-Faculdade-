from fastapi import FastAPI

from backend.app.routes.rotas_clientes import router as clientes_router

app = FastAPI(title="API PE Webstandard")
app.include_router(clientes_router)