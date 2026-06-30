# Topic 35: Initialization Scripts (The Boot Sequence)

## 1. High-Level Theory: Cold Starts vs Warm Starts
When a human developer joins a company, they spend Week 1 reading the `README.md`, installing Node, running `npm install`, and setting up `.env` files.
When an AI Agent is spawned in a Workbench (Topic 32) and told "Fix the button on the homepage", it faces a **Cold Start**.

If the Agent immediately tries to run `npm run build`, it will fail because `npm install` was never run. The Agent will waste 5 expensive LLM cycles trying to debug missing packages.

**Initialization Scripts (Init Scripts)** solve this. They are deterministic, hardcoded bash scripts that prepare the Agent's environment *before* the LLM is ever invoked.

### The Standard Boot Sequence
1. **Clone:** `git clone [repo]`
2. **Install:** `npm ci` or `pip install -r requirements.txt`
3. **Seed:** Load a mock SQLite database so the Agent can actually test data fetching.
4. **Wake LLM:** Give the LLM control of the newly warmed-up environment.

### Why this matters
LLM tokens are expensive. Standard bash scripts are practically free. You should never pay an LLM to figure out how to install dependencies if a `package.json` already exists. Automate the setup.

## 2. Industry Standard Frameworks
- **Devcontainers / Docker Compose:** The industry standard for defining the exact Init Scripts required to spin up a developer environment predictably.

## 3. The Worst-Case Scenarios 🚩

> [!CAUTION]
> **The Secret Leak**
> If your Init Script pulls production `.env` variables into the Agent's workspace, the Agent might accidentally `console.log` your AWS keys into a public PR, or a Prompt Injection (Topic 27) might steal them.
> **Production Fix:** Init Scripts must ALWAYS generate fake, local mock credentials (e.g., `STRIPE_KEY=test_123`) and boot up local mock servers (like LocalStack) rather than giving the Agent access to real cloud infrastructure.

## 4. Practice Lab
The `production_init_scripts.py` file demonstrates a Workbench Orchestrator that strictly executes a deterministic Boot Sequence before handing control over to the probabilistic LLM.
