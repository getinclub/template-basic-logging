# LLM Call Logging

## Objective
If you don't log your LLM calls, you are flying blind in production. When a user complains that the AI hallucinated or took 30 seconds to respond, you will have absolutely no idea what happened.

The simplest way to implement observability without buying an expensive cloud platform is to wrap your LLM calls in a Python **Decorator**. This intercepts the prompt, measures the latency, and dumps the structured data into a local `.jsonl` file for analysis.

## Instructions
1. Open `logger.py`.
2. Implement the `log_llm_call` decorator. 
   - A decorator is a function that returns a wrapper function.
   - Inside the wrapper, record `time.time()` before calling the underlying `llm_function(prompt)`.
   - Call the function to get the response.
   - Record `time.time()` again to calculate the `latency_sec`.
   - Create a dictionary with three keys: `"prompt"`, `"response"`, and `"latency_sec"`.
   - Open `llm_logs.jsonl` in append mode (`"a"`) and write the dictionary using `json.dumps()` followed by a newline `\n`.
   - Finally, return the LLM's response.
3. Run tests using `pytest` to verify your decorator seamlessly logs data in the background without interrupting the application flow!

## Setup
```bash
pip install -r requirements.txt
```

## Running Tests
```bash
pytest test_logger.py
```
