import asyncio
from fastapi import FastAPI 
from fastapi.middleware.cors import CORSMiddleware
from app.routes import cahce_routes
from app.core.ttl_manager import run_ttl_background_pruner

app = FastAPI(title="High-Performance Hybrid LRU/LFU System")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(cache_routes.router)

@app.on_event("startup")
async def handle_application_startup():
    asyncio.create_task(run_ttl_background_pruner())
    print(" In-Memory Custom Engine Framework running active routing loops.")
    