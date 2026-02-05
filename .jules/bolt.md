## 2026-02-05 - Efficient Pagination Counts
**Learning:** SQLAlchemy's `len(result.scalars().all())` fetches ALL rows into memory to count them. This is an O(N) memory and time operation where N is the total dataset size.
**Action:** Always use `select(func.count()).select_from(Model).where(...)` to count rows in the database (O(1) memory) for pagination.
