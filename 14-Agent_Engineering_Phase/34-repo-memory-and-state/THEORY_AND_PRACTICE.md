# Topic 34: Repo Memory and State

## 1. High-Level Theory: Contexting a 100k Line App
If you ask an AI to fix a bug in a massive enterprise repository, you cannot stuff all 100,000 lines of code into the context window. It will crash, or cost $20 per prompt.

**Repo Memory** is how you solve this. You must dynamically build a map of the repository, exactly like how your IDE (VSCode) indexes files so you can use `Cmd + Click` to jump to definitions.

### The 3 Layers of Repo Memory
1. **The File Tree (Skeleton):** A lightweight text representation of the folder structure (e.g., `src/components/Button.tsx`). This is always in the context window.
2. **The AST Index (The Map):** A database mapping every function name to its file location (`getUser -> src/api/user.ts`). 
3. **The Vector DB (The Semantic Search):** A database of code chunks. If the user asks "Where do we handle Stripe payments?", the Agent searches the Vector DB for "stripe payments" and finds `billing.js`.

### Why this matters
When an Agent needs to edit `Button.tsx`, it doesn't need to read the entire app. It looks at the File Tree, searches the AST to find dependencies, and only loads the 3 specific files it actually needs to edit. This keeps the prompt under 5,000 tokens.

## 2. Industry Standard Frameworks
- **LlamaIndex Code Splitter:** Excellent for chunking Python/JS files intelligently for Vector DBs.
- **Cursor IDE (Codebase Indexing):** The commercial gold standard for this pattern.

## 3. The Worst-Case Scenarios 🚩

> [!CAUTION]
> **The Stale Index Trap**
> The Agent edits `src/utils.js` and changes `formatDate()` to `formatDateTime()`. But the Agent's AST Index isn't updated. 5 minutes later, it tries to edit another file and hallucinates calling the old `formatDate()` function, breaking the build.
> **Production Fix:** The Agent Workbench MUST re-index the repository (or incrementally update the AST database) *after every single file write*. Repo Memory must be highly synchronized with the actual filesystem state.

## 4. Practice Lab
The `production_repo_memory.py` file demonstrates how an Agent uses a simulated File Tree and AST Index to find and retrieve exact pieces of code, rather than loading the whole project into its context.
