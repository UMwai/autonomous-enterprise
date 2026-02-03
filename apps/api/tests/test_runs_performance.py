import pytest
from unittest.mock import AsyncMock, MagicMock
from sqlalchemy.ext.asyncio import AsyncSession
from ae_api.api.v1.endpoints.runs import list_runs
from ae_api.db.models import Run

@pytest.mark.asyncio
async def test_list_runs_optimized_count():
    # Mock session
    mock_session = AsyncMock(spec=AsyncSession)

    # Mock result for count query
    # The optimized implementation calls .scalar()
    mock_result_count = MagicMock()
    mock_result_count.scalar.return_value = 10 # 10 runs total

    # Mock result for data query
    mock_result_data = MagicMock()
    mock_result_data.scalars.return_value.all.return_value = []

    # Configure execute to return count result first, then data result
    mock_session.execute.side_effect = [mock_result_count, mock_result_data]

    # Call list_runs
    await list_runs(session=mock_session, page=1, page_size=10)

    # Verify that scalar() was called on the first result (the count query)
    mock_result_count.scalar.assert_called()
    # Verify that scalars().all() was NOT called on the count result
    mock_result_count.scalars.assert_not_called()

    # Verify execute was called twice
    assert mock_session.execute.call_count == 2
