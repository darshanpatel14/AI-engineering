# Topic 09: Function Calling (Tool Use)

## 1. High-Level Theory: Giving AI Hands
An LLM is a brain in a jar. It can read text and write text, but it cannot *do* anything. It cannot check the weather, it cannot execute code, it cannot query a database.

**Function Calling** (also known as Tool Use) is how we give the LLM hands.
Instead of the LLM trying to guess the weather in Paris, it pauses its generation and outputs a JSON object saying: `"Hey application, please run the get_weather('Paris') function for me"`.

Your Node.js/Python application receives this JSON, physically executes the API call, and passes the result back to the LLM. The LLM then reads the result and writes a natural language sentence: *"It is currently 72 degrees in Paris."*

### The Flow:
1. **Define:** You give the LLM a JSON Schema defining all the functions it is allowed to use.
2. **LLM Request:** The user asks a question. The LLM realizes it needs a tool, and outputs a Tool Call JSON.
3. **Execution:** Your App executes the local function.
4. **Resolution:** Your App sends the data back to the LLM. The LLM answers the user.

## 2. Industry Standard Frameworks
- **OpenAI / Anthropic APIs:** Function Calling is a native feature built into modern API endpoints.
- **LangChain / Vercel AI SDK:** These frameworks automate the complex back-and-forth loop of parsing the tool call, running the local code, and returning the result.

## 3. The Worst-Case Scenarios 🚩

> [!CAUTION]
> **The Bobby Tables Vulnerability (Code Execution)**
> If you give an LLM a tool like `execute_sql(query)` or `run_bash(command)`, a malicious user can prompt inject the LLM into deleting your database or stealing environment variables.
> **Production Fix:** Never give an LLM unchecked write access or raw code execution without a strict Sandbox (like E2B) or Human-in-the-Loop approval.

## 4. Practice Lab
The `production_functions.py` file simulates the back-and-forth communication loop between an Application and an LLM utilizing Tool Calls.
