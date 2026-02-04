import pytest
from unittest.mock import AsyncMock, MagicMock
from sqlalchemy.ext.asyncio import AsyncSession
from ae_api.api.v1.endpoints.runs import list_runs
from ae_api.db.models import Run, RunStatus, RunType
from datetime import datetime

@pytest.mark.asyncio
async def test_list_runs_optimized_count():
    # Mock session
    session = AsyncMock(spec=AsyncSession)

    # Mock Run object for the second query
    mock_run = MagicMock(spec=Run)
    mock_run.id = "run-123"
    mock_run.project_id = "proj-123"
    mock_run.workflow_id = "wf-123"
    mock_run.run_type = RunType.BUILD
    mock_run.status = RunStatus.COMPLETED
    mock_run.tokens_used = 100
    mock_run.cost_incurred = 0.5
    mock_run.error_message = None
    mock_run.created_at = datetime.now()
    mock_run.updated_at = datetime.now()

    # Result for the COUNT query (first call)
    # We want to verify that the code calls `scalar_one()` (optimized)
    # AND DOES NOT call `scalars().all()` (unoptimized)
    count_result = MagicMock()
    count_result.scalar_one.return_value = 1

    # If the code calls `scalars()`, it's inefficient.
    # In the OLD code: `len(count_result.scalars().all())`
    count_result.scalars.side_effect = RuntimeError("Inefficient counting detected! Use func.count()")

    # Result for the DATA query (second call)
    data_result = MagicMock()
    data_result.scalars.return_value.all.return_value = [mock_run]

    # Configure session.execute to return these in order
    session.execute.side_effect = [count_result, data_result]

    # Call the function
    try:
        response = await list_runs(session=session, page=1, page_size=20)

        # Verify response
        assert response.total == 1
        assert len(response.runs) == 1
        assert response.runs[0].id == "run-123"

        # Verify optimized count was used
        count_result.scalar_one.assert_called_once()

    except RuntimeError as e:
        if "Inefficient counting detected" in str(e):
            pytest.fail("Test failed: The code is using inefficient counting (scalars().all()).")
        raise e
