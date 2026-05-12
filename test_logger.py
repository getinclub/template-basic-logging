import pytest
import os
import json
import time
from logger import log_llm_call

# Applying the student's decorator to a mock LLM function
@log_llm_call
def mock_llm_call(prompt: str) -> str:
    time.sleep(0.1) # Simulate network delay
    return f"Response to: {prompt}"

def test_llm_decorator_logging():
    # Cleanup previous logs
    if os.path.exists("llm_logs.jsonl"):
        os.remove("llm_logs.jsonl")
        
    # Execute the wrapped function twice
    response1 = mock_llm_call("Hello AI")
    response2 = mock_llm_call("What is the weather?")
    
    # Check that the decorator didn't break the original return values
    assert response1 == "Response to: Hello AI"
    assert response2 == "Response to: What is the weather?"
    
    # Check that the log file was successfully created
    assert os.path.exists("llm_logs.jsonl"), "The log file 'llm_logs.jsonl' was not created!"
    
    # Read and parse the JSONL file
    with open("llm_logs.jsonl", "r") as f:
        lines = f.readlines()
        
    assert len(lines) == 2, f"Expected 2 lines in the log file, found {len(lines)}"
    
    log1 = json.loads(lines[0])
    log2 = json.loads(lines[1])
    
    assert log1["prompt"] == "Hello AI"
    assert log1["response"] == "Response to: Hello AI"
    assert "latency_sec" in log1, "Missing latency_sec field"
    assert log1["latency_sec"] >= 0.1, "Latency was not calculated correctly (expected >= 0.1s)"
    
    assert log2["prompt"] == "What is the weather?"
