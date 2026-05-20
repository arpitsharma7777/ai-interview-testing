import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../..')))
from unittest.mock import patch, MagicMock
from app.pipeline import process_audio_to_evaluation

def test_stt_output_feeds_correctly_into_llm_prompt():
    # Mock STT returning a transcription
    def mock_stt(audio_bytes):
        return {"text": "A linked list stores nodes with pointers."}

    # Mock LLM capturing what prompt it received
    captured_prompt = {}
    def fake_llm(prompt):
        captured_prompt['value'] = prompt
        return {"score": 6, "feedback": "Correct but shallow."}

    with patch('app.pipeline.whisper_client', mock_stt), \
         patch('app.pipeline.call_bedrock', fake_llm):
        process_audio_to_evaluation(audio_bytes=b'fake_audio')

    # The LLM must receive the exact STT text — no truncation, no corruption
    assert 'linked list' in captured_prompt['value']
    assert 'pointers' in captured_prompt['value']

def test_process_audio_to_evaluation_actual():
    result = process_audio_to_evaluation(b"fake_audio")
    assert result == {"score": 6, "feedback": "Correct but shallow."}
