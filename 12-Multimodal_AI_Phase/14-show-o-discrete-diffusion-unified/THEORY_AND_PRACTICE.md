# Topic 14: Show-o (Discrete Diffusion Unified)

## 1. High-Level Theory: Blurring the Lines
We know that Diffusion models denoise images. We know that Autoregressive models predict text.
**Show-o** asked a crazy question: *What if we use Diffusion math to predict Text?*

Show-o is a unified model that uses **Discrete Diffusion**.
Instead of denoising pixels (Continuous math), it starts with an array of `<MASK>` text tokens. It then "denoises" the text, replacing the `<MASK>` tokens with actual words, refining the sentence over multiple steps just like an image generator clears up a blurry picture!

### The Power of Omni-Generation
Because Show-o uses Discrete Diffusion for both Text and Images, it can do things normal LLMs cannot do.
If a standard LLM makes a mistake on word #5, it cannot go back and fix it (Autoregressive models only move forward).
Show-o generates the *entire sentence* at once, and can go back and edit/refine word #5 during the denoising steps.

## 2. Industry Standard Frameworks
- **Show-o:** A research model representing a paradigm shift in how we think about Text generation (moving from Left-to-Right prediction, to Full-Sequence Denoising).

## 3. The Worst-Case Scenarios 🚩

> [!CAUTION]
> **The Latency Penalty**
> Standard LLMs are fast because they generate text linearly and you can stream the words to the user instantly. Show-o generates text using Diffusion. You cannot stream the words to the user because the *entire sentence* is blurry until the very last denoising step.
> **Production Fix:** Discrete Diffusion models are not suitable for low-latency chatbots. They are best used as "Reasoning" or "Editing" models running in the background.

## 4. Practice Lab
The `production_show_o.py` file simulates generating text using Discrete Diffusion, showing how an entire sentence starts as `<MASK>` tokens and slowly resolves into English.
