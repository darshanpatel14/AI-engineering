# Topic 20: OpenAI Preparedness & DeepMind FSF

## 1. High-Level Theory: The Convergence of Safety Frameworks
Just as Anthropic has the RSP (Topic 19), OpenAI has the **Preparedness Framework**, and Google DeepMind has the **Frontier Safety Framework (FSF)**.

While they use different acronyms, they all converge on the exact same principles of Autonomous System management.

### The Universal Safety Protocol
If you abstract the rules from OpenAI, DeepMind, and Anthropic, you get the universal checklist for deploying advanced AI:
1. **Pre-Deployment Evals:** You must run automated suites (like METR, Topic 21) to test if the model can autonomously replicate, hack servers, or lie to humans.
2. **Capability Thresholds (Levels):** You must grade the model's risk as Low, Medium, High, or Critical.
3. **Commitments:** If a model scores "Critical" on Chemical/Biological/Nuclear risk, the company *commits* to not deploying the model to the public API, no matter the financial cost.
4. **Internal Red Teaming:** Dedicated teams whose only job is to try and break the model (Topic 06).

### Why this matters
As an AI Engineer, if you are building Enterprise Software, your clients (Banks, Healthcare, Government) will ask you: "What is your safety framework?" You cannot say "We use Llama Guard." You must say: "We follow the DeepMind Frontier Safety Framework, our agents are rated at Level 2, and we have Propose-then-Commit containment."

## 2. Industry Standard Frameworks
- **OpenAI Preparedness Framework:** Tracks CBRN (Chemical, Biological, Radiological, Nuclear), Cybersecurity, Persuasion, and Model Autonomy.
- **DeepMind FSF:** Tracks similar metrics, specifically focusing on the point where models can execute long-horizon, multi-step plans (Topic 01) autonomously.

## 3. The Worst-Case Scenarios 🚩

> [!CAUTION]
> **The Capability vs Containment Race**
> In late 2023, rumors circulated about "Q*", an internal OpenAI model that suddenly solved novel math problems. If a model's capabilities suddenly jump (an emergent property) overnight, the containment infrastructure might instantly become obsolete.
> **Production Fix:** Frameworks like OpenAI's Preparedness mandate that safety infrastructure must be built *ahead* of the capability curve. You do not build a cage after the tiger escapes. You build the ASL-3 cage while you are still training the ASL-2 tiger.

## 4. Practice Lab
The `production_preparedness.py` file demonstrates a universal scorecard evaluator that maps an Agent's capabilities to the OpenAI/DeepMind risk levels.
