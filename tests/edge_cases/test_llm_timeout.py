import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../..')))
import pytest
from unittest.mock import patch, AsyncMock
from httpx import AsyncClient, ASGITransport
from app.main import app
import httpx

@pytest.mark.asyncio
async def test_llm_timeout_returns_503_not_crash():
    with patch(
        "app.services.llm.call_bedrock",
        new_callable=AsyncMock,
        side_effect=httpx.TimeoutException("Bedrock timeout")
    ):
        async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as client:
            response = await client.post("/submit-answer", json={
                "session_id": "sess_002",
                "answer": "Trees are hierarchical data structures."
            })
    assert response.status_code == 503
    assert response.json()["detail"] == "AI service temporarily unavailable. Please retry."
