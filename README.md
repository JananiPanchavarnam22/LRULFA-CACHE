# LRU/LFU Custom Cache Engine

A high-performance custom caching engine implemented in Python that supports both **Least Recently Used (LRU)** and **Least Frequently Used (LFU)** eviction policies.

## 🚀 Features
* **Dual Eviction Policies**: Switch seamlessly between LRU (recency-based) and LFU (frequency-based) cache management.
* **Efficient Lookups**: O(1) time complexity for cache hits using optimized hash map structures.
* **Background Pruning**: Automatic cleanup strategies to maintain maximum cache capacity constraints.

## 🛠️ Project Structure
```text
├── app/
│   ├── core/
│   │   ├── cache_engine.py  # Main cache storage and switching logic
│   │   └── ttl_manager.py   # Handles time-to-live or expiration rules
│   └── routes/
│       └── cache_routes.py  # API endpoints for cache interaction
├── .env                     # Local configuration/environment keys (ignored by git)
├── .gitignore               # Excludes sensitive and temporary tracking files
└── requirements.txt         # Project package dependencies
```

## ⚙️ Installation & Setup

1. **Clone the repository:**
   ```bash
   git clone https://github.com
   cd LRULFA-CACHE
   ```

2. **Set up environment variables:**
   Create a local `.env` file in the root directory:
   ```env
   CACHE_CAPACITY=5
   BACKGROUND_PRUNE_INTERVAL=60
   EVICTION_POLICY=LRU
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the application:**
   ```bash
   python app/main.py
   ```
