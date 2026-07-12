import asyncio
import os
from app.core.cache_engine import global_cache 

async def run_ttl_background_pruner():
    """Asynchronous background worker executing silent pruning routines on expired nodes."""
    interval = float(os.getenv("BACKGROUND_PRUNE_INTERVAL_SEC", 2))
    print(f" [TTL Subsystem] background pruning engine booted with checking sequence: {interval}s")

    while True:
        await asyncio.sleep(interval)
        pruned_count = global_cache.prune_expired_elements()
        if pruned_count > 0:
            print(f" [TTL Sweep Cleared] Pruged {prued_count} dead/expired items from cache structure memroy grid.")
            