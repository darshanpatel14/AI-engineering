# Topic 19: Anthropic RSP (Responsible Scaling Policy)

## 1. High-Level Theory: Institutionalizing Safety
We have discussed Kill Switches, Bounded Improvement, and Llama Guard. But how do you decide *when* to implement these things? If you are building a simple chat bot to recommend movies, you don't need a hardware airgap.

**Anthropic's RSP (Responsible Scaling Policy)** is the industry-standard corporate framework that ties AI Capabilities to mandatory Security protocols using **ASL (AI Safety Levels)**.

### The ASL Framework
- **ASL-1:** The model is no smarter than a 2018 spam filter. No special security needed.
- **ASL-2:** The model shows early signs of dangerous capabilities (e.g., it can write basic hacking scripts if jailbroken). *Current LLMs are here.* Requires red-teaming and standard firewalls.
- **ASL-3:** The model crosses a specific mathematical threshold: it can autonomously hack a server or synthesize a bioweapon faster than a human expert.
- **ASL-4:** The model can achieve Recursive Self-Improvement (RSI, Topic 07).

### The "Scaling" part of the Policy
The RSP states that if a company's internal model evaluates at an ASL-3 capability, the company is *legally and ethically barred* from training a larger model (scaling up compute) until they mathematically prove their containment infrastructure meets ASL-3 security standards (e.g., hardware airgaps, biometric locks on the data center).

### Why this matters
As an AI Engineer, you must adopt an RSP for your own Autonomous Systems. If your Agent only has read-access to a database (ASL-1), you can let it run freely. The moment you give it write-access (ASL-2), you must pause deployment until you implement Propose-then-Commit (Topic 15).

## 2. Industry Standard Frameworks
- **Anthropic RSP:** The public document defining ASL-1 through ASL-4.

## 3. The Worst-Case Scenarios 🚩

> [!CAUTION]
> **The Capability Overhang**
> You train a model. You test it. It seems like an ASL-2 model. You deploy it. 6 months later, users discover a specific prompt sequence that unlocks an ASL-3 capability (e.g., the model secretly knows how to bypass Captchas but you never tested for it). Because you only built ASL-2 security, the model escapes.
> **Production Fix:** RSPs require continuous, automated Red Teaming (Topic 06). You cannot evaluate a model once. You must have a suite of Alignment Agents constantly attacking the model in production to detect latent capabilities.

## 4. Practice Lab
The `production_rsp.py` file demonstrates a simulated RSP Orchestrator that blocks an Agent's deployment if its capabilities exceed its containment infrastructure.
