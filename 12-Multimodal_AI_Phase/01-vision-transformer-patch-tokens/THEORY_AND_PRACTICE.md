# Topic 01: Vision Transformers (ViT) & Patch Tokens

## 1. High-Level Theory: How AI "Sees"
Historically, Convolutional Neural Networks (CNNs) ruled computer vision. They processed images pixel-by-pixel, looking for edges and textures.
But in 2020, Google changed everything with the **Vision Transformer (ViT)**.

Instead of pixel-by-pixel, ViT chops an image up into a grid of squares (Patches), just like chopping a pizza.
Each patch is flattened into a math Vector (an Embedding), and these patches are fed into a standard Text Transformer (like the one that powers ChatGPT).
To the Transformer, an image patch is treated exactly the same as a word token! 
- Text: `[ "The", "cat", "sat" ]`
- Vision: `[ <Patch_TopLeft>, <Patch_TopRight>, ... ]`

### Why this matters
Because vision is now using the exact same architecture as language (Transformers), we can finally combine them. This is the birth of true Multimodal AI.

## 2. Industry Standard Frameworks
- **HuggingFace `transformers`:** Provides native implementations of ViT.
- **PyTorch Image Models (timm):** The absolute gold standard library for finding pre-trained Vision Transformers.

## 3. The Worst-Case Scenarios 🚩

> [!CAUTION]
> **The Resolution Bottleneck**
> If you train a ViT to chop a 224x224 image into 16x16 patches, it expects exactly 196 patches. If a user uploads a massive 4K image, the model will crash or completely corrupt the data because the math dimensions no longer align.
> **Production Fix:** You must strictly resize and crop user images to the exact resolution the ViT expects *before* passing it into the neural network.

## 4. Practice Lab
The `production_vit.py` file demonstrates how an image is mathematically chopped into patches and converted into "visual tokens" that an LLM can understand.
