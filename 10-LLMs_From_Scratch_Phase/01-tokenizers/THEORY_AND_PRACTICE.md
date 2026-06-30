# Topic 01: Tokenizers

## 1. High-Level Theory: The Language of LLMs
Neural networks do not understand text. They only understand vectors of numbers (matrices).
To pass the word "Hello" into an LLM, we must first convert it into numbers. This is the job of the **Tokenizer**.

A Tokenizer is a fundamental component of every LLM. It maps raw string text into an array of integers (Tokens). Each integer corresponds to a specific sub-word in the model's Vocabulary.

### Tokenization Strategies
1. **Character-level:** (Vocab size ~100). Every letter is a token. Very long sequences, poor semantic meaning.
2. **Word-level:** (Vocab size ~1,000,000+). Every word is a token. Huge vocabulary, suffers from Out-Of-Vocabulary (OOV) errors for typos or new words.
3. **Sub-word (BPE / WordPiece):** (Vocab size ~50,000 to 100,000). The Gold Standard. Breaks words into common sub-strings. E.g., "unfriendly" -> "un" + "friend" + "ly".

## 2. Industry Frameworks: HuggingFace & Tiktoken
- **Tiktoken:** OpenAI's hyper-fast BPE tokenizer for GPT-3/4.
- **HuggingFace `tokenizers`:** The industry standard library written in Rust. It powers almost every open-source model (Llama, Mistral, BERT).

## 3. The Worst-Case Scenarios 🚩

> [!CAUTION]
> **The Trailing Whitespace Bug**
> Different tokenizers handle spaces differently. Some treat `" Hello"` (with a space) as a completely different token ID than `"Hello"` (no space). If you prompt a model and accidentally include a trailing space at the end of your prompt, the model might fail to auto-complete the word correctly because the token boundary is shifted.
> **Production Fix:** Always use the exact tokenizer that the model was trained with. Never mix and match (e.g., do not use the Llama 3 tokenizer to calculate sequence lengths for GPT-4). Be incredibly careful with `strip()` functions when feeding few-shot examples into an LLM.

## 4. Practice Lab
The `production_tokenizers.py` file demonstrates how the OpenAI `tiktoken` library converts raw text into integer tokens, and how those integers are mapped back to text.
