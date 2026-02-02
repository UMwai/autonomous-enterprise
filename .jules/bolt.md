## 2026-02-02 - Database Model vs Schema Drift
**Learning:** Found significant drift between SQLAlchemy models and the actual database schema defined in Alembic migrations. `Artifact` model was missing `run_id` column which existed in DB. Many ForeignKeys lacked `index=True` in models but had manual indexes in migrations.
**Action:** When working with DB models, always verify against `alembic/versions/` to ensure models reflect the actual schema. Don't assume models are the source of truth for what's in production.
