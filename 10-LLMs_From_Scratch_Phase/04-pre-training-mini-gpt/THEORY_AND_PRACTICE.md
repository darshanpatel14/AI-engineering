# Topic 04: Pre-Training a Mini GPT

## 1. High-Level Theory: The Transformer Engine
We have tokenized our text (Topic 1) and built a data pipeline to feed it in batches (Topic 3). Now we must build the actual brain: **The Transformer Architecture**.

Invented by Google in 2017 ("Attention is All You Need"), the Transformer is the architecture behind every modern LLM.
A GPT (Generative Pre-trained Transformer) consists of a few core layers:
1. **Token Embeddings:** Maps the integer Token ID to a dense mathematical vector.
2. **Positional Embeddings:** Tells the model the order of the words (because Transformers inherently process all words in parallel, they have no concept of sequence without this).
3. **Transformer Blocks (Attention + MLP):** The core computing engine. Self-Attention allows words to look at other words in the sequence to gather context. The MLP (Feed Forward Network) processes that context.
4. **Language Modeling Head (Linear Classifier):** Takes the final output vector and maps it back to the vocabulary size to predict the probability of the *next token*.

## 2. Industry Frameworks: PyTorch `nn.Module`
Almost all open-source models (Llama, Mistral) are written using PyTorch's `nn.Module`. 
You define the layers in the `__init__` function, and you define how data flows through them in the `forward()` function.

## 3. The Worst-Case Scenarios 🚩

> [!CAUTION]
> **The Vanishing/Exploding Gradient**
> If you stack 100 Transformer blocks on top of each other, the math multiplications will either shrink to zero (vanishing) or explode to infinity (NaN errors) during backpropagation. The model will completely fail to learn.
> **Production Fix:** Modern architectures rely heavily on **Residual Connections** (adding the input of a layer directly to its output, bypassing the math) and **Layer Normalization** (RMSNorm) to keep the variances of the activations perfectly stable throughout deep networks.

## 4. Practice Lab
The `production_minigpt.py` file demonstrates how to assemble a bare-bones Mini GPT using PyTorch. It defines the Embedding layer, a simulated Transformer Block, and the final classification head required to output next-token probabilities.
