# Topic 03: AlphaEvolve (Evolutionary Coding)

## 1. High-Level Theory: Darwinian Algorithms
Most Coding Agents (like Devin) use the **Propose-then-Commit** model: The LLM writes a fix, tests it, and if it works, commits it.

**Evolutionary Coding (e.g., AlphaEvolve, AlphaCode)** takes a radically different approach inspired by Biology. Instead of writing *one* solution, the LLM generates a "Population" of 1,000 slightly different, highly random code solutions.

### The Evolutionary Pipeline
1. **Mutation (Generation):** The LLM generates 1,000 different sorting algorithms. Some are fast, some are slow, some don't even compile.
2. **Natural Selection (Evaluation):** The system compiles all 1,000 scripts and runs them against a massive unit test suite. 990 scripts fail. 10 pass.
3. **Fitness Scoring:** The 10 surviving scripts are timed. The fastest one is declared the "Winner".
4. **Crossover:** The Agent takes the Winner, mutates it 1,000 more times, and repeats the cycle.

### Why this matters
Humans write code logically. Evolution writes code randomly. Google's AlphaCode used this exact pipeline to achieve human-level performance in competitive programming (Codeforces) by generating millions of mutations and relying on strict compilers to filter the garbage.

## 2. Mathematical Concept: Genetic Algorithms (GA)
In a GA, a solution is a "Chromosome" $C$. 
The Agent applies a mutation function: $C' = M(C) + \epsilon$ (where $\epsilon$ is random LLM temperature noise).
The Fitness Function $F(C)$ evaluates the execution time. 
The algorithm strictly maximizes $F(C)$ across generations. It works exceptionally well for algorithmic optimization but poorly for UI/UX design (which lacks a strict mathematical fitness function).

## 3. The Worst-Case Scenarios 🚩

> [!CAUTION]
> **The Sandbox Meltdown**
> If you ask an LLM to generate 1,000 random Bash scripts and you execute them simultaneously on your Macbook, your machine will instantly crash, lock up, or delete its own OS. Random mutation inevitably generates destructive code (e.g., `rm -rf /`, `while(1) fork()`).
> **Production Fix:** Evolutionary Coding MUST be run in isolated, ultra-secure cloud Sandboxes (like E-2B or Firecracker microVMs) with strict CPU and Memory limits (cgroups).

## 4. Practice Lab
The `production_alphaevolve.py` file demonstrates a minimal Evolutionary Coding loop, showing how an Agent generates a population of code, runs natural selection, and finds the optimal survivor.
