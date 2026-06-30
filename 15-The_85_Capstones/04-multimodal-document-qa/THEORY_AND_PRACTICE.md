# Capstone 04: Multimodal Document QA

## 1. High-Level Theory: The "Blind" RAG Problem
If you take an Annual Financial Report PDF and run it through a standard text extractor (like PyPDF), it will rip out all the text but completely ignore the Bar Charts, Graphs, and Tables. 

When a user asks, *"What was our Q3 Revenue?"*, the standard RAG system fails because that data was trapped inside a JPEG image of a pie chart. Standard LLMs are "blind" to images.

### The Solution: Vision-Language RAG
To build a production Document QA system, we must treat PDFs as **Images**, not just Text.
1. **Partitioning:** We use advanced libraries like `unstructured` to slice the PDF into distinct elements: Text Blocks, Table Blocks, and Image Blocks.
2. **Vision Summarization:** We take every Image Block and Table Block, and we pass it to a **Vision-Language Model (VLM)** (like Llama-3.2-Vision or GPT-4o). We ask the VLM: *"Describe this chart in high detail."*
3. **Embedding:** We embed the VLM's *text description* of the chart into our Vector Database. 
4. **Retrieval:** When the user asks about Q3 Revenue, the system matches the text, retrieves the original image, and passes *both* the image and the text to the final VLM to generate the answer.

## 2. Industry Frameworks: `Unstructured` & `LangChain`
In production, you never write your own PDF parsing logic. PDFs are a nightmare format. We use `unstructured.io` which uses computer vision models under the hood (like YOLOX) to detect where the bounding boxes of tables and images are located on the page.

## 3. The Worst-Case Scenarios 🚩

> [!CAUTION]
> **OCR Hallucinations (The 0 vs O problem)**
> If an image contains a table with a critical financial number like `1,000,000`, a cheap Vision model might misread it as `1,O0O,000` (using letters instead of numbers) or miss a zero entirely. 
> **Production Fix:** For strict tabular data, do not rely purely on VLMs. Route tables through a deterministic OCR engine (like Tesseract or AWS Textract) and parse them into Markdown tables before embedding.

> [!WARNING]
> **Massive Latency Spikes**
> If a user uploads a 100-page PDF containing 40 images, passing all 40 images to a VLM for summarization during the upload phase can take 5+ minutes.
> **Production Fix:** This ingestion pipeline MUST be moved to an asynchronous background worker (like Celery/RabbitMQ) so the user's web interface doesn't freeze while the document is being processed.

## 4. Practice Lab
The `production_multimodal_qa.py` file demonstrates how to route images to a Vision model for summarization before storing them in a Vector DB.
