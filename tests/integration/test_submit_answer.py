import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../..')))
import pytest
from unittest.mock import AsyncMock, patch
from httpx import AsyncClient, ASGITransport
from app.main import app
from asgi_lifespan import LifespanManager

@pytest.mark.asyncio
async def test_submit_answer_returns_score():
    mock_llm_response = {
        "score": 7,
        "feedback": "Good explanation of recursion.",
        "follow_up": "Can you explain tail recursion?"
    }
    with patch(
        "app.services.llm.call_bedrock",
        new_callable=AsyncMock,
        return_value=mock_llm_response
    ):
        async with LifespanManager(app):
            async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as client:
                response = await client.post("/submit-answer", json={
                    "session_id": "sess_001",
                    "question_id": "q_42",
                    "answer": "Recursion is when a function calls itself..."
                })
            assert response.status_code == 200
            data = response.json()
            assert "score" in data
            assert "follow_up" in data
            assert 0 <= data["score"] <= 10

@pytest.mark.asyncio
async def test_actual_call_bedrock():
    from app.services.llm import call_bedrock
    res = await call_bedrock("Hello")
    assert res == {"score": 7, "feedback": "Good", "follow_up": "Explain more"}