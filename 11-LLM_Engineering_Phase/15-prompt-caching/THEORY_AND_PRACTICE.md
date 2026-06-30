# Topic 15: Prompt Caching

## 1. High-Level Theory: Saving Money on Big Contexts
Semantic Caching (Topic 11) is for caching the *Answer* to a question.
**Prompt Caching** is for caching the *Context* you send to the LLM.

Imagine you are building a coding assistant. Every time the user asks a question, you inject the entire 100,000-token Codebase into the prompt as Context.
If the user asks 10 questions in a row, you are paying to send that 100,000-token Codebase 10 times. That is incredibly expensive and slow.

With **Prompt Caching** (supported by Anthropic and OpenAI), the API provider keeps your 100,000 tokens of context active in their VRAM for 5-15 minutes. 
The next time you send a prompt, you just send the new 10-token question. The API provider stitches it to the cached 100,000 tokens instantly.

### The Benefits
- **Cost:** Cached input tokens are usually discounted by 50% to 90%.
- **Latency:** Time-to-First-Token (TTFT) drops dramatically because the massive context block doesn't need to be processed again.

## 2. Industry Standard Frameworks
- **Anthropic Claude API:** Native support via `ephemeral` cache control markers.
- **OpenAI API:** Native support (it happens automatically in the background if the start of your prompt matches exactly).

## 3. The Worst-Case Scenarios 🚩

> [!CAUTION]
> **The Dynamic Prefix Trap**
> OpenAI's prompt caching only works if the *beginning* of the prompt matches exactly. If you put the current timestamp `[12:01 PM]` at the very beginning of your system prompt, every single prompt will be unique, and you will get a 0% cache hit rate.
> **Production Fix:** Always put static, heavy data (System instructions, huge documents) at the *top* of the prompt. Put dynamic, changing data (timestamps, user questions) at the very *bottom*.

## 4. Practice Lab
The `production_prompt_caching.py` file demonstrates the correct way to order a prompt to ensure maximum cache hit rates on modern APIs.
