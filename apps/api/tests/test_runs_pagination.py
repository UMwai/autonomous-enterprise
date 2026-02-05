import pytest
from unittest.mock import AsyncMock, MagicMock

from ae_api.api.v1.endpoints.runs import list_runs


@pytest.mark.asyncio
async def test_list_runs_uses_efficient_count():
    """
    Verify that list_runs uses a COUNT query instead of fetching all rows.
    The unoptimized version fetches all rows (scalars().all()) and counts them in python.
    The optimized version should use SELECT COUNT(...) and fetch a scalar.
    """
    mock_session = AsyncMock()

    # Setup mock results
    # We expect 2 calls to execute:
    # 1. Count query
    # 2. Data query

    mock_count_result = MagicMock()
    # Setup returns so that unoptimized code works (returns list) and optimized code works (returns int)
    # Simulating fetching all rows returns a list
    mock_count_result.scalars.return_value.all.return_value = ["item"] * 50
    mock_count_result.scalar.return_value = 50
    mock_count_result.scalar_one.return_value = 50

    mock_data_result = MagicMock()
    mock_data_result.scalars.return_value.all.return_value = []

    mock_session.execute.side_effect = [mock_count_result, mock_data_result]

    await list_runs(session=mock_session, page=1, page_size=10)

    # Verify the first query result was accessed efficiently
    # Optimized code should call scalar() or scalar_one()
    # Unoptimized code calls scalars().all()

    was_optimized = mock_count_result.scalar.called or mock_count_result.scalar_one.called
    was_unoptimized = mock_count_result.scalars.return_value.all.called

    assert was_optimized, (
        "The count query result should be accessed via .scalar() or .scalar_one(), "
        "avoiding loading all rows."
    )
    assert not was_unoptimized, (
        "The code should not load all rows via .scalars().all() for counting."
    )
