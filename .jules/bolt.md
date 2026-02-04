## 2024-02-04 - Pagination Efficiency
**Learning:** `list_runs` endpoint was loading all rows into memory to count them (`len(scalars().all())`), causing O(N) memory usage.
**Action:** Replaced with `select(func.count()).select_from(query.subquery())` for O(1) counting. Always check pagination logic for full table scans.
