import logging
import uvicorn
from contextlib import asynccontextmanager

# --- PREREQUISITES ---
# pip install fastapi uvicorn pydantic langchain langchain-community
# Ollama running locally: `ollama run llama3.2:1b`

logging.basicConfig(level=logging.INFO, format='%(message)s')

try:
    from fastapi import FastAPI, HTTPException
    from pydantic import BaseModel, Field
    from langchain_community.chat_models import ChatOllama
    from langchain_core.prompts import ChatPromptTemplate
except ImportError:
    logging.error("Missing libraries! Run: pip install fastapi uvicorn pydantic langchain")
    exit()

# ==========================================
# ENTERPRISE COMPONENT 1: GLOBAL STATE (LIFESPAN)
# ==========================================
# We load the model ONCE when the server starts, NOT on every request!
ml_models = {}

@asynccontextmanager
async def lifespan(app: FastAPI):
    logging.info("🚀 [SERVER STARTUP]: Loading LLM into memory...")
    # This happens exactly once.
    ml_models["llm"] = ChatOllama(model="llama3.2:1b", temperature=0)
    yield
    logging.info("🛑 [SERVER SHUTDOWN]: Cleaning up resources...")
    ml_models.clear()

app = FastAPI(title="Acme Corp LLM API", lifespan=lifespan)

# ==========================================
# ENTERPRISE COMPONENT 2: API SCHEMAS
# ==========================================
# Strict validation for incoming requests
class ChatRequest(BaseModel):
    user_id: str = Field(..., description="The ID of the user making the request.")
    prompt: str = Field(..., min_length=1, max_length=1000)

# Strict validation for outgoing responses
class ChatResponse(BaseModel):
    status: str
    reply: str

# ==========================================
# ENTERPRISE COMPONENT 3: THE ENDPOINT
# ==========================================
@app.post("/api/v1/chat", response_model=ChatResponse)
async def chat_endpoint(request: ChatRequest):
    """Production-grade endpoint with error handling and schema validation."""
    logging.info(f"📩 Received request from User: {request.user_id}")
    
    # 1. Retrieve the global LLM
    llm = ml_models.get("llm")
    if not llm:
        raise HTTPException(status_code=500, detail="LLM not initialized.")
        
    # 2. Build the prompt
    prompt_template = ChatPromptTemplate.from_messages([
        ("system", "You are a polite AI API. Respond in exactly one sentence."),
        ("human", "{user_input}")
    ])
    chain = prompt_template | llm
    
    # 3. Execution with Exception Handling
    try:
        logging.info("🧠 Processing with LLM...")
        response = chain.invoke({"user_input": request.prompt})
        
        return ChatResponse(
            status="success",
            reply=response.content
        )
        
    except Exception as e:
        # [WORST CASE MITIGATION]: Never leak raw stack traces to the user!
        logging.error(f"❌ LLM Failure: {e}")
        raise HTTPException(status_code=503, detail="The AI service is currently unavailable.")

# ==========================================
# MOCK EXECUTION FOR LAB
# ==========================================
def run_mock_request():
    """Simulates sending an HTTP request to the FastAPI server."""
    import asyncio
    
    async def simulate():
        logging.info("\n▶️ Simulating an incoming API Request...")
        req = ChatRequest(user_id="user_123", prompt="What is the capital of France?")
        try:
            # We call the function directly here just to mock it without running uvicorn
            res = await chat_endpoint(req)
            print("\n" + "=" * 50)
            print("✅ API RESPONSE (HTTP 200)")
            print("=" * 50)
            print(res.model_dump_json(indent=2))
        except Exception as e:
            print(f"Failed: {e}")
            
    asyncio.run(simulate())

if __name__ == "__main__":
    print("\n=== TOPIC 13: PRODUCTION APP (FASTAPI) ===\n")
    
    # Normally you would run: `uvicorn production_app_demo:app --reload`
    # For this lab, we mock the lifespan and execute a fake request.
    
    import asyncio
    async def mock_lifespan_and_run():
        async with lifespan(app):
            run_mock_request()
            
    asyncio.run(mock_lifespan_and_run())
