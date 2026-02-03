## 2024-12-16 - [SQLAlchemy Pagination Performance]
**Learning:** Naively counting records with `len(await session.execute(query).scalars().all())` is a major performance bottleneck as it loads all records into memory.
**Action:** Always use `query.with_only_columns(func.count()).order_by(None)` (or `select(func.count()).select_from(...)`) to perform efficient server-side counting.
