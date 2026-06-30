import logging
import asyncio
import time

# --- PREREQUISITES ---
# (We simulate Parallel Tool Calling to reduce latency)

logging.basicConfig(level=logging.INFO, format='%(message)s')

async def fake_weather_api(city: str):
    """Simulates a slow 2-second API call."""
    logging.info(f"      🌍 Requesting weather for {city}...")
    await asyncio.sleep(2)
    return f"20C in {city}"

async def simulate_sequential_execution(cities: list):
    """The old way: slow and sequential"""
    logging.info("   ▶️ [SEQUENTIAL EXECUTION (The Old Way)]")
    start = time.time()
    
    for city in cities:
        # JS: `await fetchWeather(city)`
        await fake_weather_api(city)
        
    duration = time.time() - start
    logging.info(f"   ⏱️ Finished in {duration:.1f} seconds.\n")

async def simulate_parallel_execution(cities: list):
    """The new way: fast and concurrent"""
    logging.info("   ▶️ [PARALLEL EXECUTION (The New Way)]")
    start = time.time()
    
    # JS: `await Promise.all(cities.map(c => fetchWeather(c)))`
    tasks = [fake_weather_api(city) for city in cities]
    await asyncio.gather(*tasks)
    
    duration = time.time() - start
    logging.info(f"   ⏱️ Finished in {duration:.1f} seconds.\n")

async def run_parallel_demo():
    print("\n" + "=" * 50)
    print("🚀 PARALLEL TOOL CALLS")
    print("=" * 50)
    
    user_request = ["Tokyo", "Paris", "New York"]
    logging.info(f"User asked for weather in: {user_request}\n")
    
    await simulate_sequential_execution(user_request)
    await simulate_parallel_execution(user_request)

    print("\n" + "=" * 50)
    print("📈 ENGINEERING TAKEAWAY")
    print("=" * 50)
    print("Modern LLMs do not return a single tool call; they return an ARRAY of")
    print("tool calls. It is your job as the backend engineer to parse that array")
    print("and execute the functions concurrently using Promise.all() or Asyncio.")
    print("This drastically reduces the time a user spends waiting for the Agent")
    print("to finish its work.")

if __name__ == "__main__":
    print("\n=== TOPIC 13-03: PARALLEL TOOLS ===\n")
    asyncio.run(run_parallel_demo())
