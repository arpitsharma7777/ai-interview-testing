def whisper_client(audio_bytes):
    # Dummy implementation for testing
    return {"text": "A linked list stores nodes with pointers."}


def call_bedrock(prompt: str):
    # Dummy implementation for testing
    return {"score": 6, "feedback": "Correct but shallow."}


def process_audio_to_evaluation(audio_bytes):
    # Dummy implementation for testing
    stt_result = whisper_client(audio_bytes)
    prompt = stt_result["text"]
    return call_bedrock(prompt)
