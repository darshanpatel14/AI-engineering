# Topic 33: Instructions as Executable Constraints

## 1. High-Level Theory: Enforcing the Prompt
You write a massive system prompt: `"You are a senior React developer. ALWAYS use Tailwind for styling. NEVER use inline styles."`
The Agent writes the code. It uses inline styles.

Why? Because LLMs are probabilistic text generators. System prompts are "suggestions", not "laws". 

If you want an Agent to strictly follow a rule, you cannot rely on text. You must convert the textual rule into an **Executable Constraint** (code that physically blocks the Agent from proceeding if it disobeys).

### The Implementation
1. **The Rule:** "No inline styles."
2. **The Constraint (AST Linter):** You write a Python/JS script that parses the Abstract Syntax Tree (AST) of the Agent's generated code. If it finds `style={{color: 'red'}}`, it throws a fatal error.
3. **The Enforcement:** The Workbench runs the constraint script. If it fails, the Agent is blocked from committing the file and forced into a Reflexion loop (Topic 03) to fix it.

### Why this matters
This is the secret to enterprise-grade AI coding. You don't prompt the LLM to write perfect code; you build an orchestration pipeline that physically rejects imperfect code until the LLM fixes it.

## 2. Industry Standard Frameworks
- **ESLint / Ruff:** Standard linters used as executable constraints.
- **Tree-sitter:** Used to parse Agent-generated code into ASTs for custom rule enforcement.

## 3. The Worst-Case Scenarios 🚩

> [!CAUTION]
> **The Infinite Fix Loop**
> Agent writes bad code. Constraint throws an error: `Error line 42`. Agent reads the error, gets confused, and writes the *exact same bad code*. Constraint throws the error again. Loop continues until timeout.
> **Production Fix:** Constraint errors must be Highly Contextual. Do not just throw a traceback. Your constraint script must output: `[CONSTRAINT FAILED]: You used inline styles on line 42. Our project rules mandate Tailwind CSS. Rewrite line 42 using Tailwind classes (e.g., className="text-red-500").`

## 4. Practice Lab
The `production_executable_constraints.py` file demonstrates how to translate a fuzzy text prompt ("Don't use inline styles") into a hardcoded Python script that enforces the rule on the Agent's output.
