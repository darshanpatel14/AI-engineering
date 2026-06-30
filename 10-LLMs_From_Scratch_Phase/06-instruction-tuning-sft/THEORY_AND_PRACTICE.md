# Topic 06: Instruction Tuning (SFT)

## 1. High-Level Theory: From Base Model to Chatbot
If you finish Pre-Training (Topic 4) on 10 Trillion tokens of internet text, you get a **Base Model**.
If you prompt a Base Model with: `"What is the capital of France?"`
It might answer: `"What is the capital of Germany? What is the capital of Italy?"` (It just tries to complete the pattern of a Trivia Quiz document it saw on the internet).

To make it a useful Chatbot, you must do **Supervised Fine-Tuning (SFT)**, also known as Instruction Tuning.

### The Chat Template
You curate a high-quality dataset of ~100,000 Human-written Q&A pairs.
You wrap them in special structural tokens (e.g., `<|user|>`, `<|assistant|>`).
You train the model *only* on this dataset for a few epochs. 
The model learns that when it sees `<|user|> [text] <|assistant|>`, it should stop rambling and instead answer the question directly in a helpful tone.

## 2. Industry Frameworks: ChatML & HuggingFace SFTTrainer
- **ChatML:** OpenAI's markup language (now widely adopted) for structuring multi-turn conversations into a single string using special tokens.
- **TRL (Transformer Reinforcement Learning) `SFTTrainer`:** HuggingFace's library that abstracts away the complexity of formatting datasets for Instruction Tuning.

## 3. The Worst-Case Scenarios 🚩

> [!CAUTION]
> **The Attention Masking Bug**
> In SFT, the prompt is: `<|user|> What is 2+2? <|assistant|> 4`. 
> If you calculate Loss on the *entire sequence*, the model gets penalized for "failing" to predict the user's question (`"What is 2+2?"`). This ruins the model.
> **Production Fix:** You must use **Target Masking**. You set the labels for the User prompt tokens to `-100` (in PyTorch, `CrossEntropyLoss` ignores `-100`). The model's loss is *only* calculated on its ability to predict the Assistant's response (`"4"`).

## 4. Practice Lab
The `production_sft.py` file demonstrates how to format raw text into a standard ChatML prompt and apply Target Masking, ensuring the model only learns from the Assistant's response and not the User's prompt.
