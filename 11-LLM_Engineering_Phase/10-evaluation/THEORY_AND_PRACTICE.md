# Topic 10: LLM-as-a-Judge (Evaluation)

## 1. High-Level Theory: Who Guards the Guards?
When you build standard software, you write Unit Tests (e.g., `assert(2+2 == 4)`).
You cannot do this with AI. The LLM might output "4", or "The answer is four", or "Four". An exact string match will fail.

**How do you unit test creativity?**
You use another AI to test the AI. This is called **LLM-as-a-Judge**.

You take the output of your main application LLM, and you feed it into a separate, highly capable LLM (like GPT-4). You give the Judge LLM a strict rubric (e.g., "Score this answer from 1-5 based on hallucination. Did it make up facts?"). The Judge outputs a JSON object with a score and an explanation.

### Key Metrics to Evaluate:
- **Faithfulness / Hallucination:** Did the model stick to the provided context, or did it make things up?
- **Answer Relevance:** Did it actually answer the user's question, or did it ramble?
- **Toxicity:** Is the output safe for users?

## 2. Industry Standard Frameworks
- **Ragas:** An amazing Python framework specifically designed to evaluate RAG pipelines using LLM-as-a-Judge.
- **TruLens:** Another framework for evaluating and tracking LLM applications.

## 3. The Worst-Case Scenarios 🚩

> [!CAUTION]
> **Judge Bias**
> LLM Judges have biases. They often prefer longer answers, even if they are wrong. They also prefer answers written by their own model family (GPT-4 prefers GPT-3.5 answers over Claude answers).
> **Production Fix:** Always use the smartest model available for the Judge (e.g., Claude 3.5 Sonnet or GPT-4o), keep rubrics extremely specific, and force the Judge to output Chain-of-Thought reasoning *before* it outputs the score.

## 4. Practice Lab
The `production_evals.py` file demonstrates how to build an LLM-as-a-Judge unit test, forcing the judge to output structured JSON with reasoning and a binary Pass/Fail score.
