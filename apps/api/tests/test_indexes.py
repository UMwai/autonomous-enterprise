from ae_api.db.models.artifact import Artifact
from ae_api.db.models.genesis import ProductSpec, TaskGraph, TechnicalSpec


def test_missing_indexes_verification():
    """
    Verify that specific columns have indexes.
    """

    def has_index(model, column_name):
        # check indexes defined on the table
        if hasattr(model, "__table__"):
            for index in model.__table__.indexes:
                for col in index.columns:
                    if col.name == column_name:
                        return True
        return False

    failures = []

    if not has_index(Artifact, "run_id"):
        failures.append("Artifact.run_id")

    if not has_index(ProductSpec, "niche_id"):
        failures.append("ProductSpec.niche_id")

    if not has_index(TechnicalSpec, "product_spec_id"):
        failures.append("TechnicalSpec.product_spec_id")

    if not has_index(TaskGraph, "technical_spec_id"):
        failures.append("TaskGraph.technical_spec_id")

    assert not failures, f"Missing indexes on: {', '.join(failures)}"
