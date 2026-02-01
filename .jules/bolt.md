## 2024-12-17 - Schema Drift & Manual Migrations
**Learning:** Models and migrations can drift significantly. `0001_initial_schema.py` contained indexes (e.g., `ix_runs_project_id`) that were missing from `Run` model definitions. Assuming the model is the source of truth for the DB state is dangerous.
**Action:** Always verify existing migrations before adding "missing" indexes. If indexes exist in DB but not model, update model to match, but do NOT add them to new migration.
