import logging

# --- PREREQUISITES ---
# (We simulate the failure of OCR vs the spatial understanding of a VLM)

logging.basicConfig(level=logging.INFO, format='%(message)s')

def simulate_legacy_ocr(financial_table_image: str):
    """
    OCR extracts characters but completely ignores spatial layout and grids.
    """
    logging.info("   ▶️ [PIPELINE: LEGACY OCR (Tesseract)]")
    # It just reads left to right, ignoring the table columns!
    raw_text = "Revenue 2023 2024 Expenses $500 $600 Profit $200 $300"
    
    logging.info(f"      Extracted Text: {raw_text}")
    logging.info("      ❌ FAIL: The LLM cannot figure out which number belongs to which year.")
    return raw_text

def simulate_modern_vlm(financial_table_image: str):
    """
    A VLM looks at the pixels, understands the lines of the table,
    and natively constructs a Markdown or JSON representation.
    """
    logging.info("   ▶️ [PIPELINE: MODERN VLM (Qwen2-VL)]")
    
    # The VLM understands spatial relationships natively
    structured_markdown = """
| Metric   | 2023 | 2024 |
|----------|------|------|
| Revenue  | $500 | $600 |
| Expenses | $200 | $300 |
    """
    
    logging.info(f"      Extracted Structure:{structured_markdown}")
    logging.info("      ✅ SUCCESS: Perfect spatial understanding.")
    return structured_markdown

def run_document_demo():
    print("\n" + "=" * 50)
    print("🚀 DOCUMENT UNDERSTANDING (KILLING OCR)")
    print("=" * 50)
    
    image = "Financial_Q3_Report_Table.png"
    
    simulate_legacy_ocr(image)
    print("\n")
    simulate_modern_vlm(image)

    print("\n" + "=" * 50)
    print("📈 ENGINEERING TAKEAWAY")
    print("=" * 50)
    print("Do not use OCR libraries (like PyTesseract) for complex documents.")
    print("They strip away all visual context (arrows, grids, font sizes).")
    print("Modern VLMs look at the document as an image and can directly output")
    print("perfect Markdown or JSON, preserving the semantic meaning of the layout.")

if __name__ == "__main__":
    print("\n=== TOPIC 12-22: DOCUMENT UNDERSTANDING ===\n")
    run_document_demo()
