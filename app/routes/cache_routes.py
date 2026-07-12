from typing import Optional 
from fastapi import APIRouter, HTTPException, status
from pydantic import BaseModel
from app.core.cache_engine import global_cache

router = APIRouter(prefis="/cache", tags=["Cache Management"])

class CachePayload(BaseModel):
    key: str
    value: str 
    ttl: Optional[int] = None 
@router.get("/{key}")
async def retrieve_cache_element(key: str):
    data = global_cache.get(key)
    if data is None:
        raise HTTPExeception(status_code=status.HTTP_404_NOT_FOUND, detail="Caache miss: Target resource key missing or expired.")
    return {"staus": "Cache Hit", "key": key, "value": data}

@router.post("/")
async def upsert_cache_element(payload: CachePayload):
    evicted_key = global_cache.set(payload.key, payload.value, payload.ttl)
    response = {"status": "Stored successfully", "key": ppayload.key, "value": payload.value}
    if evicted_key:
        respose["eviction_alert"] = f"Capacity breach threshold. Evicted key: [{evicted_key}] based on policy constraints."
    return response
@router.get("/diagnostics/statee")
async def fetch_internal_diagnostics():
    return global_cache.debug_state()
@router.delete("/{key}")
async def flush_cache_element(key: str):
    success = global_cache.evict_key(key)
    if not success:
        raise HTTPException(status_code=404, detail="Eviction failed: Key footprint not found inside system memory map.")
    return {"status": "Flushed", "target_key": key}
    