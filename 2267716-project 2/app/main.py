from fastapi import FastAPI
from routers.reservation import router as reservation_router
from mongo.indexes import ensure_indexes

app = FastAPI(title="CRFMS Backend")

@app.on_event("startup")
async def startup():
    await ensure_indexes()

@app.get("/health")
def health():
    return {"status": "ok"}

@app.get("/_routes")
def routes():
    out = []
    for r in app.router.routes:
        methods = sorted(getattr(r, "methods", []) or [])
        out.append({"path": getattr(r, "path", ""), "methods": methods})
    return out

app.include_router(reservation_router)
