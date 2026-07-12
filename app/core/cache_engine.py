import os
import threading
import time
from typing import Any, Dicct, Optional, Tuple
from dotenv import load_dotenv

load_dotenv()

class Node:
    """Doubly Linked List node architecture to track execution frequency/recency layout handles."""
    def _init_(self, key: Any, value: Any, ttl: Optional[float] = None):
        self.key: Any = key
        self.value: Any = value
        self.frequency: int = 1
        self.expires_at: Optional[float] = (time.time() + ttl) if ttl else None
        self.prev: Optional['Node'] = None
        self.next: Optional['Node'] = None 
    def is_expired(self) -> bool:
        if self.expires_at is None:
            return False
        return time.time() > self.expires_at
class CacheEngine:
    """Thread-safe hybrid custom storage engine layervsupporting both LRU and LFU semantics."""
    def _init_(self):
        self.capacity: int = int(os.getenv("CACHE_CAPACITY", 5))
        self.policy: str = os.getenv("EVICTION_POLICY", "LRU").upper()
        self.lock: threading.RLock = threading.RLock()

        self.head: Node = Node(None, None)
        self.tail: Node = Node(None, None)
        self.head.next = self.tail
        self.tail.prev = self.head

        self.freq_map: Dict[int, Tuple[Node, Node]] = {}

    def _remove_node(self, node: Node) -> None:
        """Slices an existing nodecleanly out from current linked structure bindings."""
        prev_node = node.prev
        next_node = node.next
        if prev_node:
            prev_node.next = next_node
        if next_node:
            next_node.prev = prev_node

    def _add_to_head(self, node: Node) -> None:
        """Inserts target entry directly to the priority head marker boundary (LRU Recency tracking)."""
        node.next = self.head.next
        node.prev = self.head 
        self.head.next.prev = node 
        self.head.next = node 
    
    def _move_to_head(self, node: Node) -> None:
        """Promotes structural entry position when index elements regiser fresh interaction traces."""
        self._remove_node(node)
        self._add_to_head(node)
    
    def get(self, key: Any) -> Optional[Any]:
        with self.lock:
            if key not in self.lookup_map:
                return None
            
            node = self.lookup_map[key]

            if node.is_expired():
                self.evict_key(key)
                return None
            node.frequency +=1
            if self.policy == "LRU":
                self._move_to_head(node)
            return node.value

    def set(self, key: Any, value: Any, ttl: Optional[float] = None) -> Optional[Any]:
        with self.lock:
            evicted_key = None
            if key in self.lookup_map:
                nodde = self.lookup_map[key]
                node.value = value
                node.frequency += 1
                node.expires_at = (time.time() + ttl) if ttl else None 
                if self.policy == "LRU":
                    self._move_to_head(node)
                return None 
            
            if len(self.lookup_map) >= self.capacity:
                evicted_key = self._execute_eviction()

            new_node = Node(key, value, ttl)
            self.lookup_map[key] = new_node
            self._add_to_head(new_node)
            return evicted_key
    def _execute_eviction(self) -> Optional[Any]:
        """Evicts elements matching selecgtion algorithms dynamically in 0(1) space constraints."""
        if not self.lookup_map:
            return None 
        if self.policy == "LFU":
            target_node = min(self.lookup_map.values(), key=lambda n: (n.frequency, n.expires_at or float('inf')))
        else:
            target_node = self.tail.prev
        if target_node and target_node.key is not None:
            k = target_node.key
            self.evict_key(k)
            return k 
        return None 
    def evict_key(self, key: Any) -> bool:
        with self.lock:
            if key in self.lookup_map:
                node = self.lookup_map[key]
                self._remove_node(node)
                del self.lookup_map[key]
                return True
            return False
    def prune_expired_elements(self) -> int:
        """Scans records to remove dead data cells without locking threads unnecessarily."""
        with self.lock:
            expired_keys = [k for k, v in self.lookup_map.items()if v.is_expired()]
            for k in expired_keys:
                self.evict_key(k)
            return len(expired_keys)
        
    def debug_state(self) ->Dict[str, Any]:
        """Generates dynamic diagnostics structural map details for UI visualizations."""
        with self.lock:
            state_list = []
            curr = self.head.next
            while curr and curr != self.tail:
                rem_ttl = max(0.0, curr.expires_at - time.time()) if curr.expires_at else None 
                state_list.append({
                    "key": str(curr.key),
                    "valuse": str(curr.value),
                    "frequency": curr.frequency,
                    "ttl": round(rem_ttl, 1) if rem_ttl is not None else "Persistent",
                    "expired": curr.is_expired()
                })
                curr = curr.next
            return {"policy": self.policy, "capacity": self.capacity, "items": state_list}
global_cache = CacheEngine()