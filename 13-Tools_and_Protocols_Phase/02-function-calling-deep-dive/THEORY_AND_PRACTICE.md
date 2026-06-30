# Topic 02: Function Calling Deep Dive

## 1. High-Level Theory: Prompting with Schemas
In Topic 01, we saw the LLM output JSON. But how does it know *what* JSON to output?
You have to explicitly teach it the signature of your function.

You do this using **JSON Schema**. 
JSON Schema is an industry standard (heavily used in JavaScript/TypeScript) for defining the shape of an object. You pass this schema to the LLM in the `tools` array of the API request.

### The Anatomy of a Tool Definition:
```json
{
  "name": "create_user",
  "description": "Creates a new user in the database. Call this when a user signs up.",
  "parameters": {
    "type": "object",
    "properties": {
      "email": { "type": "string", "description": "The user's email address" },
      "age": { "type": "integer" }
    },
    "required": ["email"]
  }
}
```

## 2. Industry Standard Frameworks
- **Pydantic (Python):** Automatically generates JSON schemas from Python classes.
- **Zod (JavaScript/TypeScript):** The absolute gold standard for Node.js developers to define tool schemas and pass them to the Vercel AI SDK.

## 3. The Worst-Case Scenarios 🚩

> [!CAUTION]
> **The Vague Description Failure**
> The `description` field is not just documentation for human developers. It is literally part of the LLM's prompt! If you name your tool `fetch_data` and give it no description, the LLM will have no idea when to use it, and will hallucinate inputs.
> **Production Fix:** Treat the `description` field of your tool like a system prompt. Be highly specific: "Use this tool ONLY to fetch live stock prices. Do NOT use it for historical data."

## 4. Practice Lab
The `production_function_calling.py` file demonstrates how the `description` field dictates the LLM's routing behavior, and shows how Python Pydantic (similar to JS Zod) creates these schemas.
