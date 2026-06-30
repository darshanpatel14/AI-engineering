# Capstone 09: Code Migration Agent

## 1. High-Level Theory: The "Blind Rewrite" Trap
A massive use case for AI in Enterprise is code migration (e.g., upgrading thousands of Python 2 scripts to Python 3, or migrating from React Class Components to Functional Components). 

If you just pass a file to an LLM and say *"Translate this"*, the LLM will often generate code that *looks* right but contains subtle syntax errors, missing imports, or indentation bugs. If you blindly commit this to your codebase, you will break the build.

### The Solution: AST Validation + Test Loops
A Production Migration Agent does not just write code; it mathematically proves the code is valid.
1. **The Translation Phase:** The LLM translates the code.
2. **The AST Phase:** Before the code is ever saved, the Agent uses `ast.parse()` to compile an Abstract Syntax Tree. If there is a syntax error, the AST parser instantly throws an error, and the Agent is forced to rewrite it.
3. **The Test Phase:** The Agent runs the pre-existing Unit Tests on the newly translated code. If the tests fail, the Agent reads the Traceback and debugs its own translation.

## 2. Industry Frameworks: LangChain & `ast`
We use LangChain to manage the debugging loop, but we rely heavily on Python's native `ast` library to act as the strict mathematical gatekeeper.

## 3. The Worst-Case Scenarios 🚩

> [!CAUTION]
> **Semantic Bugs Surviving Translation**
> Syntax is easy to check. Semantics are hard. An LLM might perfectly translate Python 2 to Python 3 with 0 syntax errors, but accidentally flip a `>=` sign to a `>` sign. 
> **Production Fix:** A Code Migration Agent is absolutely useless if your repository doesn't have 95%+ Unit Test coverage. The AI relies entirely on the Unit Tests to catch semantic logic flaws during the translation phase.

> [!WARNING]
> **Destructive Overwrites**
> If the Agent gets stuck in a loop and hallucinates a completely blank file, it might overwrite the original source file, destroying the legacy code before it's safely migrated.
> **Production Fix:** Never overwrite the original file in place. Always write to a `_v2.py` file, or enforce that the Agent operates strictly on a new git branch so a human can diff the changes before merging.

## 4. Practice Lab
The `production_migration_agent.py` file demonstrates a LangChain ReAct agent equipped with an AST Validator tool and a Unit Test runner tool. It proves how you can force an LLM to guarantee its code is runnable.
