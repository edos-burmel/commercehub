from fastapi import FastAPI

from app.modules.products.router import router as product_router

app = FastAPI(title="CommerceHub API")

@app.get("/health")
async def health_check():
    return {"status": "ok", "service": "CommerceHub"}

app.include_router(product_router)