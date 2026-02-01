import pytest
from sqlalchemy import inspect
from ae_api.db.models.genesis import NicheCandidate, ProductSpec, TechnicalSpec, TaskGraph, TrendDocument
from ae_api.db.models.run import Run
from ae_api.db.models.artifact import Artifact

def test_foreign_keys_are_indexed():
    """Verify that all foreign keys have indexes defined in the model."""
    models_to_check = [
        (NicheCandidate, ["project_id"]),
        (ProductSpec, ["project_id", "niche_id"]),
        (TechnicalSpec, ["project_id", "product_spec_id"]),
        (TaskGraph, ["project_id", "technical_spec_id"]),
        (Run, ["project_id", "workflow_id"]),
        (Artifact, ["project_id", "run_id"]),
        (TrendDocument, ["source", "source_id"])
    ]

    for model, expected_indexes in models_to_check:
        mapper = inspect(model)
        for column_name in expected_indexes:
            column = mapper.columns[column_name]
            # Check if index=True is set on the column or if unique=True (which implies index)
            has_index = column.index or column.unique
            assert has_index, f"Column {column_name} in {model.__name__} should be indexed"
