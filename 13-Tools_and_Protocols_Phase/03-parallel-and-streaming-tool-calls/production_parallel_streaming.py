import logging
import asyncio
import time

# --- PREREQUISITES ---
# (We simulate the parallel execution of tool calls)

logging.basicConfig(level=logging.INFO, format='%(message)s')

# [WORST CASE MITIGATION]: A Semaphore prevents the LLM from DDOS'ing your backend
MAX_CONCURRENCY = 2
semaphore = asyncio.Semaphore(MAX_CONCURRENCY)

async def async_get_weather(city: str) -> str:
    """A simulated asynchronous tool function."""
    async with semaphore:
        logging.info(f"   ☁️ [TOOL START]: Fetching weather for {city}...")
        await asyncio.sleep(2.0) # Simulate a slow 2-second API call
        logging.info(f"   ✅ [TOOL DONE]: {city} weather fetched.")
        return f"{city}: Sunny"

async def execute_parallel_tools(tool_calls: list[dict]):
    """
    [ENTERPRISE COMPONENT]: Async Execution Loop
    Executes multiple tools concurrently instead of sequentially.
    """
    start_time = time.time()
    
    tasks = []
    for call in tool_calls:
        city = call["arguments"]["location"]
        # Create an async task for each tool call
        task = asyncio.create_task(async_get_weather(city))
        tasks.append(task)
        
    # Wait for all tools to finish concurrently
    results = await asyncio.gather(*tasks)
    
    end_time = time.time()
    logging.info(f"\n⏱️ Total Execution Time: {end_time - start_time:.2f} seconds")
    return results

def run_parallel_demo():
    """Demonstrates Parallel Tool Calling logic."""
    
    print("\n" + "=" * 50)
    print("🚀 PARALLEL TOOL CALLS")
    print("=" * 50)
    
    # Simulate the LLM returning multiple tool calls at once
    mock_llm_response = {
        "tool_calls": [
            {"name": "get_weather", "arguments": {"location": "Seattle"}},
            {"name": "get_weather", "arguments": {"location": "Miami"}},
            {"name": "get_weather", "arguments": {"location": "New York"}},
            {"name": "get_weather", "arguments": {"location": "Chicago"}}
        ]
    }
    
    logging.info("🧠 [LLM]: 'I need to check the weather in 4 cities. Emitting 4 parallel tool calls.'")
    
    # Execute the asynchronous pipeline
    # Note: We have 4 tools taking 2 seconds each. 
    # Because our semaphore limits concurrency to 2, it will take 4 seconds total (not 8s, and not 2s).
    asyncio.run(execute_parallel_tools(mock_llm_response["tool_calls"]))
    
    print("\n" + "=" * 50)
    print("📈 ARCHITECTURE TAKEAWAY")
    print("=" * 50)
    print("Without parallel execution, 4 slow tools would take 8 seconds.")
    print("With parallel execution + semaphore, we cut latency in half while safely preventing API rate limits.")

if __name__ == "__main__":
    print("\n=== TOPIC 13-03: PARALLEL AND STREAMING TOOL CALLS ===\n")
    run_parallel_demo()
