# Chapter 4: Evaluate AI Systems

Welcome to Chapter 4! Building on the evaluation methodologies from the previous chapter, we now apply them to evaluate the *entire system*, choose the right models (Build vs. Buy), and design a robust evaluation pipeline.

## 1. Executive Summary
Chapter 4 shifts the focus from theoretical metrics to practical system evaluation. It introduces **Evaluation-Driven Development**: the idea that you should define exactly how your application will be evaluated *before* you write any code. It covers how to measure different capabilities (Domain-Specific, Generation, Instruction-Following, and Latency), how to safely select models based on public benchmarks, and how to identify "data contamination" where models cheat on tests.

## 2. Critical Alerts & "Red Flags" 🚩
> [!WARNING]
> **Data Contamination (Training on the Test Set)**
> Never blindly trust a public leaderboard! Many open-source and proprietary models score incredibly high on benchmarks (like the bar exam or coding tests) simply because those exact questions were accidentally (or intentionally) included in their training data. 

> [!CAUTION]
> **Simpson's Paradox in Evaluation**
> Be careful when looking at aggregate scores (e.g., "Our model is 80% accurate overall!"). Model A might outperform Model B overall, but perform *worse* than Model B on every specific sub-group of users (like non-English speakers or mobile users). Always slice your evaluation data!

> [!IMPORTANT]
> **The Latency Trade-off**
> You can easily improve a model's accuracy by asking it to generate a chain-of-thought (CoT) or by running it multiple times and picking the best answer (Test-Time Compute). However, this drastically increases your Time-To-First-Token (TTFT) and Time-Per-Output-Token (TPOT). Always establish a "Usefulness Threshold" for latency.

## 3. Actionable Takeaways 🛠️
1. **Define the Usefulness Threshold:** Before testing prompts, define the exact business metrics required for success. E.g., "The chatbot must be factually consistent 95% of the time, with a TTFT of under 200ms, to be deployed."
2. **Build vs. Buy Matrix:** External APIs (OpenAI/Anthropic) are great for speed, but fail if you have strict data privacy policies (PII cannot leave your servers), require custom internal knowledge finetuning, or need absolute control over model versions. Use local open-weight models (via Ollama) when data privacy or cost-at-scale is the primary concern.
3. **Decompose Evaluation:** Don't just evaluate the final output. If your RAG system fails, was it because the *Retriever* failed to find the document, or because the *Generator* hallucinated the answer? Evaluate each step independently.

## 4. Next Steps & Resources
* [01_Deep_Dive_Concepts.md](./01_Deep_Dive_Concepts.md) - Understanding TTFT vs TPOT, SAFE Factuality checks, and the nuances of the Build vs Buy decision.
* [02_Visuals_and_Diagrams.md](./02_Visuals_and_Diagrams.md) - Mermaid charts outlining the Evaluation Workflow and Google's SAFE Fact-Checking Architecture.
* [practice_lab_pipeline.py](./practice_lab_pipeline.py) - A runnable Python script using local **Ollama** to demonstrate an AI Judge evaluating Factual Consistency, measuring latency, and preventing the AI from cheating using its internal memory!
