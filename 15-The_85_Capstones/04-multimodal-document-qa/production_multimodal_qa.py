import logging
import base64
import os

# --- PREREQUISITES ---
# pip install langchain langchain-community chromadb unstructured pdf2image pillow
# Ollama running locally: `ollama run llama3.2-vision` (MUST BE A VISION MODEL)

logging.basicConfig(level=logging.INFO, format='%(message)s')

try:
    from langchain_community.chat_models import ChatOllama
    from langchain_core.messages import HumanMessage
    from langchain_community.embeddings import HuggingFaceEmbeddings
    from langchain_community.vectorstores import Chroma
    import uuid
except ImportError:
    logging.error("Missing libraries! Run: pip install langchain langchain-community chromadb unstructured")
    exit()

# ==========================================
# ENTERPRISE COMPONENT 1: VLM SUMMARIZATION
# ==========================================
def summarize_image(image_path: str) -> str:
    """
    Takes an extracted image from a PDF and uses a Vision Model to generate
    a highly detailed textual description of the chart/image.
    """
    logging.info(f"👁️ [VISION AGENT] Analyzing image: {image_path}...")
    
    # We MUST use a Vision-capable model here.
    vlm = ChatOllama(model="llama3.2-vision", temperature=0.1)
    
    # Convert image to base64 for the API
    with open(image_path, "rb") as image_file:
        encoded_string = base64.b64encode(image_file.read()).decode('utf-8')
        
    # Build a Multimodal Prompt
    message = HumanMessage(
        content=[
            {"type": "text", "text": "Describe this image or chart in high technical detail. Extract all numbers and labels."},
            {"type": "image_url", "image_url": {"url": f"data:image/jpeg;base64,{encoded_string}"}}
        ]
    )
    
    try:
        response = vlm.invoke([message])
        logging.info(f"📝 [VISION SUMMARY]: {response.content[:100]}...")
        return response.content
    except Exception as e:
        logging.error(f"Vision Model failed. Did you pull the vision model? {e}")
        return "Image description unavailable."

# ==========================================
# ENTERPRISE COMPONENT 2: THE MULTIMODAL INGESTION
# ==========================================
def ingest_multimodal_document(extracted_texts: list, extracted_images: list):
    """
    In production, tools like `unstructured.io` will split a PDF into Texts and Images.
    We simulate receiving those two lists here.
    """
    logging.info("\n--- STARTING MULTIMODAL INGESTION ---")
    
    # 1. Initialize Vector DB
    embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")
    vector_store = Chroma(collection_name="multimodal_rag", embedding_function=embeddings)
    
    # [WORST CASE MITIGATION]: To prevent latency freezing, we would normally
    # push this image summarization loop to a Celery background worker.
    
    # 2. Process Images
    for img_path in extracted_images:
        summary = summarize_image(img_path)
        
        # We store the TEXT SUMMARY in the VectorDB, but we attach the IMAGE PATH in the metadata!
        # This is the secret to Multimodal RAG.
        doc_id = str(uuid.uuid4())
        vector_store.add_texts(
            texts=[summary], 
            metadatas=[{"source": img_path, "type": "image"}],
            ids=[doc_id]
        )
        
    # 3. Process Standard Text
    for text in extracted_texts:
        vector_store.add_texts(
            texts=[text],
            metadatas=[{"type": "text"}],
            ids=[str(uuid.uuid4())]
        )
        
    logging.info("✅ Multimodal Vector DB built successfully!")
    return vector_store

# ==========================================
# ENTERPRISE COMPONENT 3: THE RETRIEVAL LOOP
# ==========================================
def query_multimodal_rag(vector_store, query: str):
    """
    Finds the most relevant text OR image summary, and answers the user.
    """
    logging.info(f"\n🔍 [USER QUERY]: {query}")
    
    # 1. Semantic Search
    results = vector_store.similarity_search(query, k=1)
    top_result = results[0]
    
    logging.info(f"🎯 [RETRIEVED] Type: {top_result.metadata['type']}")
    
    if top_result.metadata['type'] == 'image':
        original_image_path = top_result.metadata['source']
        logging.info(f"The DB matched an image summary! Original Image: {original_image_path}")
        logging.info("In a real UI, we would display this image to the user alongside the VLM's answer.")
        print(f"\n🤖 Answer based on chart: {top_result.page_content}")
    else:
        print(f"\n🤖 Answer based on text: {top_result.page_content}")

if __name__ == "__main__":
    print("\n=== PROJECT 04: MULTIMODAL DOCUMENT QA ===\n")
    
    # Mock data representing a parsed PDF
    mock_texts = ["The company was founded in 2020 by John Doe."]
    
    # Let's create a dummy image to simulate a chart extracted from a PDF
    dummy_img_path = "mock_chart.jpg"
    if not os.path.exists(dummy_img_path):
        from PIL import Image
        img = Image.new('RGB', (100, 100), color = 'red')
        img.save(dummy_img_path)
        
    mock_images = [dummy_img_path]
    
    # Run Pipeline
    db = ingest_multimodal_document(mock_texts, mock_images)
    
    # Test Query targeting the image
    query_multimodal_rag(db, "What does the financial chart look like?")
