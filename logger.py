import json
import time
from typing import Callable

def log_llm_call(llm_function: Callable) -> Callable:
    """
    A decorator that wraps an LLM function to log its execution details.
    
    The decorator should:
    1. Define an inner `wrapper(prompt: str)` function.
    2. Record the start time.
    3. Call the `llm_function` with the provided `prompt`.
    4. Record the end time and calculate latency in seconds.
    5. Construct a dictionary with:
       - 'prompt': The input string
       - 'response': The output string
       - 'latency_sec': The time taken
    6. Append this dictionary as a JSON string to a local file named `llm_logs.jsonl`.
       (Ensure each log is on a new line).
    7. Return the response string.
    8. Return the wrapper function.
    """
    # TODO: Implement the decorator wrapper
    pass
