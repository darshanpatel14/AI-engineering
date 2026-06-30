import logging

# --- PREREQUISITES ---
# pip install pdf2image pillow torch transformers
# (We simulate the Document Parsing to highlight the DPI preprocessing requirement)

logging.basicConfig(level=logging.INFO, format='%(message)s')

def simulate_pdf_to_image(pdf_path: str, dpi: int):
    """
    [ENTERPRISE COMPONENT]: PDF Rasterization
    Converts a PDF into an image for the VLM to read.
    """
    logging.info(f"   📄 Rasterizing '{pdf_path}' at {dpi} DPI...")
    
    # Simulate the quality loss at low DPI
    if dpi < 300:
        return "<blurry_image_data>"
    else:
        return "<high_res_image_data>"

def simulate_document_vlm(image_data: str):
    """
    Simulates a model like Qwen2-VL or Nougat parsing a complex document.
    """
    logging.info("   🧠 [DOCUMENT VLM]: Analyzing visual structure...")
    
    if image_data == "<blurry_image_data>":
        logging.warning("   🚨 [VLM ERROR]: Text is illegible. Hallucinating data...")
        return "| Revenue | $?.?? |"
    else:
        logging.info("   ✅ [VLM SUCCESS]: Text is crisp. Outputting exact Markdown...")
        return "| Revenue | $4.2B |\n| Costs   | $1.1B |"

def run_document_ai_demo():
    """Demonstrates Document & Diagram Understanding."""
    
    print("\n" + "=" * 50)
    print("🚀 DOCUMENT AI: OCR-FREE PARSING")
    print("=" * 50)
    
    # -----------------------------------------------------
    # SCENARIO 1: THE 72 DPI MISTAKE
    # -----------------------------------------------------
    logging.info("\n▶️ SCENARIO 1: The Default Settings (72 DPI)")
    blurry_img = simulate_pdf_to_image("q3_financial_report.pdf", dpi=72)
    bad_result = simulate_document_vlm(blurry_img)
    logging.info(f"Result: {bad_result}")
    
    # -----------------------------------------------------
    # SCENARIO 2: PRODUCTION GRADE
    # -----------------------------------------------------
    logging.info("\n▶️ SCENARIO 2: Production Settings (300+ DPI)")
    crisp_img = simulate_pdf_to_image("q3_financial_report.pdf", dpi=300)
    good_result = simulate_document_vlm(crisp_img)
    
    print("\n" + "=" * 50)
    print("📈 ARCHITECTURE RESULTS")
    print("=" * 50)
    print("Document VLMs output raw markdown/JSON directly from pixels.")
    print(f"Extracted Table:\n{good_result}")

if __name__ == "__main__":
    print("\n=== TOPIC 12-22: DOCUMENT & DIAGRAM UNDERSTANDING ===\n")
    run_document_ai_demo()
