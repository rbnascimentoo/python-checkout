import os

from app.infra.database import create_tables
from fastapi import FastAPI
from app.checkout.route import router as checkout_router

@asyccontextmanager
async def lifespan(app: FastAPI):
    await create_tables()
    yield


app = FastAPI(title="Checkout Service", version="1.0.0", description="API for processing checkout operations")

app.include_router(checkout_router)

@app.get("/health")
async def health_check():
    return {"status": "ok"}

if __name__ == "__main__":
    import uvicorn

    host = os.getenv("HOST", "0.0.0.0")
    port = int(os.getenv("PORT", 8005))

    uvicorn.run(app, host=host, port=port)


        