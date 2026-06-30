# Deep Dive Concepts: Multimodal AI

How do we teach a text-based brain to see? 

## 1. The Vision Transformer (ViT)
Before 2020, Computer Vision relied entirely on Convolutional Neural Networks (CNNs). Then, the Vision Transformer changed everything by applying the exact same architecture used in LLMs to images.

1.  **Patching:** An image (e.g., 224x224 pixels) is sliced into a grid of 16x16 pixel "patches". 
2.  **Flattening:** Each patch is mathematically flattened into a 1D vector.
3.  **Embedding:** These vectors are passed through a linear layer to become Embeddings—meaning the AI now treats each 16x16 chunk of pixels exactly like a "word" token!
4.  **Attention:** The Transformer looks at all the patches at once and figures out which patches are related to each other (e.g., realizing that a patch containing a dog's ear is highly related to a patch containing a dog's nose).

## 2. Vision-Language Pretraining (VLP)
How do we connect the Vision Transformer (ViT) to the Text Transformer (LLM)?

*   **The Projection Layer:** The ViT outputs visual embeddings, but the LLM speaks "text embeddings". They speak different languages. A simple "Projection Layer" (a mathematical matrix multiplier) translates the visual embeddings into the LLM's text space.
*   **Cross-Attention Fusion:** As the LLM generates its response, it constantly "looks back" at the visual embeddings to guide its text generation.

## 3. Hugging Face `transformers`
Hugging Face is the NPM (Node Package Manager) of AI. 
*   **The Pipeline:** Instead of writing complex PyTorch code to patch, flatten, embed, and run attention manually, the `transformers` library abstracts it into a single `pipeline("image-to-text", model="...")` command.
*   **Local Execution:** Running Hugging Face models downloads the actual neural network weights directly to your hard drive (often in `~/.cache/huggingface/hub`) and executes the matrix math on your local CPU/GPU.
