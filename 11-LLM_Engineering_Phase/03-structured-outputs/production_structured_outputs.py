import logging
from typing import List, Literal

# --- PREREQUISITES ---
# pip install langchain langchain-community pydantic
# Ollama running locally: `ollama run llama3.2:1b`

logging.basicConfig(level=logging.INFO, format='%(message)s')

try:
    from langchain_community.chat_models import ChatOllama
    from langchain_core.prompts import ChatPromptTemplate
    from pydantic import BaseModel, Field
except ImportError:
    logging.error("Missing libraries! Run: pip install langchain langchain-community pydantic")
    exit()

# ==========================================
# ENTERPRISE COMPONENT 1: THE PYDANTIC SCHEMA
# ==========================================
# We define the EXACT shape of the data we want back from the LLM.
class ResumeExtraction(BaseModel):
    # Field descriptions actually act as prompt instructions for the LLM!
    first_name: str = Field(description="The applicant's first name")
    last_name: str = Field(description="The applicant's last name")
    
    # [WORST CASE MITIGATION]: We use a Literal to prevent hallucinated job levels.
    seniority_level: Literal["Junior", "Mid-Level", "Senior", "Executive"] = Field(
        description="Estimate the seniority based on years of experience. <3 years=Junior, 3-6=Mid-Level, >6=Senior"
    )
    
    tech_stack: List[str] = Field(description="A list of programming languages and frameworks mentioned.")

def run_structured_output_demo():
    """Demonstrates forcing the LLM to output valid JSON matching a Pydantic Schema."""
    # Temperature 0 is mandatory for data extraction to prevent hallucinations
    llm = ChatOllama(model="llama3.2:1b", temperature=0)
    
    # ==========================================
    # ENTERPRISE COMPONENT 2: STRUCTURED BINDING
    # ==========================================
    # This is the magic. It tells the LLM "You MUST output data matching this Pydantic class."
    # (Note: Not all local Ollama models support structured outputs natively, 
    # but Llama 3 does via JSON mode).
    structured_llm = llm.with_structured_output(ResumeExtraction)
    
    prompt = ChatPromptTemplate.from_messages([
        ("system", "You are an expert HR data extractor. Extract the information from the raw text."),
        ("human", "{raw_text}")
    ])
    
    chain = prompt | structured_llm
    
    raw_resume = """
    Hi, my name is Alex Rodriguez. I've been working as a Software Engineer for 8 years now. 
    I started out writing vanilla Javascript and HTML, but for the last 5 years I've been 
    exclusively building backend APIs using Python, FastAPI, and Postgres databases.
    """
    
    logging.info("📄 [RAW TEXT INPUT]:")
    logging.info(raw_resume.strip())
    
    logging.info("\n🧠 [LLM] Extracting structured data...")
    try:
        # The result is NOT a string. It is a fully instantiated Python object!
        result: ResumeExtraction = chain.invoke({"raw_text": raw_resume})
        
        print("\n" + "=" * 50)
        print("✅ STRUCTURED OUTPUT (Valid Python Object)")
        print("=" * 50)
        print(f"First Name: {result.first_name}")
        print(f"Last Name:  {result.last_name}")
        print(f"Seniority:  {result.seniority_level}")
        print(f"Tech Stack: {result.tech_stack}")
        print("=" * 50)
        
        # Easily convert it to a dictionary for database insertion
        db_payload = result.model_dump()
        logging.info(f"\n💾 Ready for Postgres insert: {db_payload}")
        
    except Exception as e:
        logging.error(f"Extraction failed: {e}")

if __name__ == "__main__":
    print("\n=== TOPIC 03: STRUCTURED OUTPUTS ===\n")
    run_structured_output_demo()
