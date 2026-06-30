# Deep Dive Concepts: Tools & Protocols

How does an LLM actually "use" a tool? It is not magic; it is just a strict backend protocol.

## 1. The Function Calling Protocol
Prior to 2023, if you wanted an AI to use a calculator, you had to aggressively prompt it: `"If you need a calculator, output the exact string <CALC> 2+2 </CALC>"`. You then had to write fragile regex parsers in your backend to find those tags.

**Function Calling** changed this. 
1.  **The Registry:** You send the LLM your system prompt, plus a massive JSON array detailing every tool you have available (e.g., `get_weather`, `query_database`), along with the exact JSON Schema of their arguments.
2.  **The Pause:** The LLM starts generating text. When it realizes it needs the weather, it *stops generating text*. It instead outputs a special JSON payload: `{"function_call": {"name": "get_weather", "arguments": {"location": "Tokyo"}}}`.
3.  **The Dispatcher:** Your Python backend (or a framework like LangChain) intercepts this JSON. It actually runs the `get_weather("Tokyo")` python function on your server.
4.  **The Resume:** Your backend takes the result (`"72 degrees"`) and injects it back into the LLM's context window. The LLM resumes generating text: `"The weather in Tokyo is currently 72 degrees."`

## 2. High-Level Frameworks: LangChain
In Chapter 10, we built a Gateway from scratch. In the industry, teams often use LangChain to abstract this.

*   **@tool Decorator:** LangChain allows you to put `@tool` above any normal Python function. LangChain automatically reads the function's docstring and type hints to generate the complex JSON Schema required by the LLM.
*   **AgentExecutor:** LangChain provides a built-in while-loop (`AgentExecutor`) that automatically handles the "Pause -> Dispatch -> Resume" cycle mentioned above, so you don't have to write the HTTP intercept logic yourself.

## 3. UI Prototyping: Gradio
Backend engineers hate writing CSS. Gradio is an open-source Python library that generates beautiful, interactive web applications for your machine learning models.
*   By passing a Python function to `gr.ChatInterface()`, Gradio instantly spins up a local web server (e.g., `localhost:7860`) with a fully functional chat window, complete with message history, loading spinners, and styling.
