# Topic 02: CLIP (Contrastive Language-Image Pretraining)

## 1. High-Level Theory: The Rosetta Stone of AI
If a ViT chops an image into patches, how does the AI actually know that a specific patch looks like a "Dog"?
OpenAI solved this in 2021 with **CLIP**.

CLIP is trained on 400 Million pairs of (Image, Text Caption) scraped from the internet.
It uses **Contrastive Learning**. 
1. It looks at an image of a dog and the text "A picture of a dog".
2. It pushes their math Embeddings (Vectors) closer together.
3. It looks at the text "A picture of a cat" and pushes that Vector far away from the dog image.

### The Result
CLIP creates a shared mathematical space where Vision and Language exist together. If you convert an image to a Vector, and the word "Dog" to a Vector, they will have a 99% Cosine Similarity. 
CLIP is the foundation of almost all modern Image Generation (Midjourney/DALL-E) and Image Understanding.

## 2. Industry Standard Frameworks
- **OpenAI CLIP:** The original weights are open source and widely used.
- **SigLIP (Google):** A modern, more efficient replacement for standard CLIP that uses a sigmoid loss function.

## 3. The Worst-Case Scenarios 🚩

> [!CAUTION]
> **The Typographic Attack**
> Because CLIP reads text on the internet, it heavily correlates text written *inside* an image with the image's meaning. If you show CLIP a picture of an Apple, but put a piece of tape on it with the word "iPod" written in sharpie, CLIP will confidently tell you it is an iPod.
> **Production Fix:** Be aware that CLIP is easily fooled by text overlays. Do not use standard CLIP for high-security visual verification without specialized OCR fallback.

## 4. Practice Lab
The `production_clip.py` file simulates Contrastive Learning math, showing how an Image Vector and a Text Vector are compared.
