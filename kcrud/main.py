from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from core.config import settings
from core.logging import setup_logging

# Setup logging first
setup_logging(level=settings.LOG_LEVEL, use_json=(settings.LOG_FORMAT == "json"))

from core.events import create_start_app_handler, create_stop_app_handler
from models.item import Item
from models.crud import CrudType
from producer import publish
from service import item_service as svc

# Constants
DEV_MODE_EMOJI = "Development 🚀"
PROD_MODE_EMOJI = "Production 🏭"

app = FastAPI(
    title=settings.PROJECT_NAME,
    version=settings.VERSION,
    description=settings.DESCRIPTION,
    openapi_url=f"{settings.API_V1_STR}/openapi.json"
)

# Set up CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.ALLOWED_HOSTS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Add startup and shutdown event handlers
app.add_event_handler("startup", create_start_app_handler(app))
app.add_event_handler("shutdown", create_stop_app_handler(app))

@app.get("/")
async def root():
    return {
        "message": "Welcome to Kafka CRUD API",
        "environment": settings.ENVIRONMENT.upper(),
        "mode": DEV_MODE_EMOJI if settings.is_development else PROD_MODE_EMOJI,
        "version": settings.VERSION,
        "debug": settings.DEBUG
    }

@app.get("/health")
async def health_check():
    return {
        "status": "healthy",
        "environment": settings.ENVIRONMENT.upper(),
        "mode": DEV_MODE_EMOJI if settings.is_development else PROD_MODE_EMOJI
    }

@app.get("/api-status")
async def api_status():
    return {
        "message": "API is running successfully",
        "environment": settings.ENVIRONMENT.upper(),
        "mode": DEV_MODE_EMOJI if settings.is_development else PROD_MODE_EMOJI,
        "version": settings.VERSION,
        "debug": settings.DEBUG,
        "endpoints": [
            "/",
            "/health",
            "/api-status",
            "/items",
            "/items/{item_id}",
            "/docs"
        ]
    }

# Optional read endpoints (direct Mongo reads)
@app.get("/items")
def list_items(limit: int = 50):
    return svc.list_items(limit)

@app.get("/items/{item_id}")
def get_item(item_id: str):
    doc = svc.read_item(item_id)
    if not doc:
        raise HTTPException(404, "Item not found")
    return doc

# Command endpoints → publish to Kafka
@app.post("/items")
def create_item(body: Item):
    env = {"type": CrudType.create.value, "entity": "item", "payload": body.model_dump()}
    publish(key=body.item_id, value=env)
    return {"status": "queued", "op": "create", "item_id": body.item_id}

@app.put("/items/{item_id}")
def update_item(item_id: str, patch: dict):
    env = {"type": CrudType.update.value, "entity": "item", "key": item_id, "payload": patch}
    publish(key=item_id, value=env)
    return {"status": "queued", "op": "update", "item_id": item_id}

@app.delete("/items/{item_id}")
def delete_item(item_id: str):
    env = {"type": CrudType.delete.value, "entity": "item", "key": item_id}
    publish(key=item_id, value=env)
    return {"status": "queued", "op": "delete", "item_id": item_id}
