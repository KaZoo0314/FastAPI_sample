"""FastAPI application."""
from fastapi import FastAPI
from .routers import items, users

app = FastAPI(
    title="FastAPI Sample",
    description="FastAPI sample application with uv and Ruff",
    version="0.1.0",
)

# ルーターの登録
app.include_router(users.router, prefix="/api/v1")
app.include_router(items.router, prefix="/api/v1")


@app.get("/")
async def root():
    """Root endpoint."""
    return {"message": "Hello, FastAPI!"}


@app.get("/health")
async def health_check():
    """Health check endpoint."""
    return {"status": "healthy"}
