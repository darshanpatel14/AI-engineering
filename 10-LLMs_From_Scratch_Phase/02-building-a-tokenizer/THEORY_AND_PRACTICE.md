# Topic 02: Building a Tokenizer (BPE)

## 1. High-Level Theory: Byte-Pair Encoding
How does OpenAI actually train the `tiktoken` vocabulary? They don't hand-write the dictionary. They use a data-driven algorithm called **Byte-Pair Encoding (BPE)**.

BPE is a compression algorithm adapted for NLP. 
### The Algorithm
1. Start with a vocabulary of raw individual characters (or bytes): `a, b, c...`
2. Take your massive training dataset (e.g., Wikipedia) and split it into characters.
3. Find the most frequently adjacent pair of tokens. (e.g., `e` and `r` often appear together).
4. Merge them into a new single token: `er`. Add `er` to the vocabulary.
5. Repeat this process N times (e.g., 50,000 times).
6. As you repeat, `er` might merge with `s` to become `ers`. Eventually, very common words like `the` become a single token, while rare words remain broken into smaller sub-word chunks.

## 2. Industry Frameworks: SentencePiece & Tiktoken
- **SentencePiece (Google):** Popularized BPE and Unigram tokenization. It treats spaces as just another character (represented by `_`), eliminating complex pre-tokenization regex logic. Llama 2 uses SentencePiece.
- **Tiktoken (OpenAI):** Uses BPE directly on raw bytes (utf-8 encoding), ensuring the tokenizer can handle any language, emoji, or symbol without throwing an Out-Of-Vocabulary error.

## 3. The Worst-Case Scenarios 🚩

> [!CAUTION]
> **The Glitch Tokens**
> During BPE training on dirty internet data, certain strings (like Reddit usernames or obscure hex codes) might appear so frequently in a small subset of the data that BPE merges them into a single token (e.g., the infamous ` SolidGoldMagikarp` token in early GPT). Because this token rarely appeared outside its niche, the LLM's weights for it were essentially random. If a user prompted the model with that exact token, the model would hallucinate wildly or crash.
> **Production Fix:** Training a tokenizer requires intense dataset deduplication and cleaning. If a weird string appears 10,000 times on a single webpage, but nowhere else, it will poison the BPE merges.

## 4. Practice Lab
The `production_bpe.py` file implements a basic BPE training loop from scratch. It finds the most frequent pair of characters in a string and merges them, demonstrating how a vocabulary is dynamically built.
