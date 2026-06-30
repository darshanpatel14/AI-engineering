# Topic 03: Parallel and Streaming Tool Calls

## 1. High-Level Theory: Faster Agents
In a basic Tool loop (Topic 01), the LLM calls a tool, waits for the result, calls the next tool, waits for the result, etc.
If a user says: "What is the weather in Tokyo, Paris, and New York?", a basic loop will take 15 seconds as it sequentially executes `get_weather` three times.

**Parallel Tool Calling** fixes this.
The LLM is smart enough to realize that all three cities can be checked at the same time. It outputs a JSON array containing *multiple* tool calls.
Your server (Node.js/Python) catches the array and fires off all three API requests concurrently using `Promise.all()` or `asyncio.gather()`. This drops the latency from 15 seconds to 5 seconds.

**Streaming Tool Calls** (Tool Streaming) is even more advanced. 
Instead of waiting for the LLM to output the *entire* JSON object before executing it, your server streams the tokens as they arrive. If the LLM generates `{"location": "Tokyo"`, your server can literally start executing the API call before the LLM has even printed the closing `}` bracket!

## 2. Industry Standard Frameworks
- **Vercel AI SDK:** Natively supports streaming tool calls using React Server Components.
- **OpenAI API:** `tool_calls` returns an array by default to support parallelism.

## 3. The Worst-Case Scenarios 🚩

> [!CAUTION]
> **The Database Connection Pool Crash**
> If you give an LLM a tool called `fetch_user_by_id`, and a user says "Fetch these 500 users", the LLM will output a parallel array of 500 tool calls. If your backend executes all 500 concurrently using `Promise.all()`, you will instantly exhaust your Postgres database connection pool and crash the server.
> **Production Fix:** Always implement a concurrency limiter (like `p-limit` in JS or `asyncio.Semaphore` in Python) when executing Parallel Tool Calls. 

## 4. Practice Lab
The `production_streaming_tools.py` file simulates catching a parallel tool call array and executing it concurrently to save time.
