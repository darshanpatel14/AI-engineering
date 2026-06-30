import logging
import requests

# --- PREREQUISITES ---
# 1. Ollama running locally: `ollama run llama3.2:1b`
#
# --- WORST CASE SCENARIO: THE INFINITE DEBATE ---
# If you don't implement a strict `MAX_REVISIONS` counter, a Writer and a Critic 
# will argue with each other until your server crashes or you go bankrupt. 
# The Writer will say "The sky is blue". The Critic will say "Be more poetic". 
# The Writer says "The sky is an azure sea". The Critic says "Too poetic, be scientific."
# -> MITIGATION: The `revisions < MAX_REVISIONS` check in our loop!

logging.basicConfig(level=logging.INFO, format='%(message)s')

OLLAMA_API_URL = "http://localhost:11434/api/generate"
MODEL_NAME = "llama3.2:1b"

def query_agent(system_prompt: str, user_prompt: str) -> str:
    """Helper function to query our local LLM."""
    prompt = f"{system_prompt}\n\nUser Request/Context: {user_prompt}"
    payload = {
        "model": MODEL_NAME,
        "prompt": prompt,
        "stream": False,
        "options": {"temperature": 0.7}
    }
    
    try:
        # JS Equivalent: const res = await fetch(...)
        response = requests.post(OLLAMA_API_URL, json=payload, timeout=30.0)
        response.raise_for_status() 
        return response.json().get("response", "").strip()
    except Exception as e:
        logging.error(f"Agent API Error: {e}")
        return ""

def run_multi_agent_critic_loop(user_task: str):
    """
    Simulates a LangGraph-style State Machine Loop with two distinct Agents.
    """
    logging.info(f"--- STARTING MULTI-AGENT SWARM ---")
    logging.info(f"TASK: '{user_task}'\n")
    
    # 1. Define our Agent Personas
    writer_system_prompt = "You are a senior software developer. Write code or technical explanations clearly. If you receive a critique, apologize and fix the exact issue mentioned."
    critic_system_prompt = "You are a ruthless, highly critical QA Reviewer. Your ONLY job is to find flaws, bugs, or missing edge cases in the code/text provided to you. Do NOT rewrite it yourself. Just output a list of critiques. If the text is absolutely perfect, reply ONLY with the word 'PASS'."
    
    # 2. State Management
    # JS Equivalent: let state = { draft: "", revisions: 0, maxRevisions: 2 };
    current_draft = ""
    revisions = 0
    MAX_REVISIONS = 2 # CRITICAL MITIGATION FOR INFINITE LOOPS
    
    # Step 1: Initial Draft by the Writer
    logging.info("🤖 [WRITER AGENT] Generating initial draft...")
    current_draft = query_agent(writer_system_prompt, user_task)
    logging.info(f"\n--- DRAFT 1 ---\n{current_draft}\n---------------\n")
    
    # The Swarm Loop
    while revisions < MAX_REVISIONS:
        revisions += 1
        
        # Step 2: The Critic reviews the draft
        logging.info(f"🕵️‍♂️ [CRITIC AGENT] Reviewing Draft {revisions}...")
        critique_prompt = f"Here is the draft. Find flaws:\n\n{current_draft}"
        critique = query_agent(critic_system_prompt, critique_prompt)
        
        # Check if the Critic approved it
        if "PASS" in critique.upper() and len(critique) < 15:
            logging.info("✅ [CRITIC AGENT] Approved! The draft is perfect.")
            break
            
        logging.info(f"\n--- CRITIQUE ---\n{critique}\n----------------\n")
        
        # Step 3: The Writer revises based on the critique
        logging.info("🤖 [WRITER AGENT] Revising draft based on feedback...")
        revision_prompt = f"Here is your original draft:\n{current_draft}\n\nHere is the QA critique. Fix it:\n{critique}"
        current_draft = query_agent(writer_system_prompt, revision_prompt)
        
        logging.info(f"\n--- REVISED DRAFT {revisions + 1} ---\n{current_draft}\n--------------------\n")
        
    if revisions >= MAX_REVISIONS:
        logging.warning("\n⚠️ [SUPERVISOR] Max revisions hit! The Swarm was forced to stop to prevent an infinite loop (and save money). Returning final draft.")
        
    logging.info("\n=== FINAL OUTPUT DELIVERED TO USER ===")
    logging.info(current_draft)

if __name__ == "__main__":
    task = "Write a python function to divide two numbers."
    run_multi_agent_critic_loop(task)
