import logging
import json

# --- PREREQUISITES ---
# (We simulate the LLM's JSON generation and the Agent's Tool execution)

logging.basicConfig(level=logging.INFO, format='%(message)s')

def get_weather(zipcode: int) -> str:
    """A simple tool that requires an integer."""
    if not isinstance(zipcode, int):
        # We simulate a strict type requirement
        raise TypeError("zipcode MUST be an integer.")
    return "Sunny, 75 degrees."

class MockLLM:
    """Simulates an LLM returning Tool Calls."""
    def __init__(self):
        self.call_count = 0
        
    def generate(self, messages: list) -> dict:
        self.call_count += 1
        
        # 1. First attempt: The LLM hallucinates a string instead of an int
        if self.call_count == 1:
            logging.info("   🧠 [LLM]: Generating tool call (Making a mistake...)")
            return {
                "role": "assistant",
                "tool_calls": [{"name": "get_weather", "arguments": '{"zipcode": "90210"}'}]
            }
            
        # 2. Second attempt: The LLM reads the error and fixes it
        elif self.call_count == 2:
            logging.info("   🧠 [LLM]: Generating tool call (Correcting mistake...)")
            return {
                "role": "assistant",
                "tool_calls": [{"name": "get_weather", "arguments": '{"zipcode": 90210}'}]
            }
            
        # 3. Third attempt: The LLM formulates the final answer
        else:
            logging.info("   🧠 [LLM]: Formulating final answer...")
            return {
                "role": "assistant",
                "content": "The weather in 90210 is Sunny, 75 degrees."
            }

def run_agent_tool_lifecycle():
    """
    [ENTERPRISE COMPONENT]: Robust Tool Execution Loop
    """
    llm = MockLLM()
    messages = [{"role": "user", "content": "What is the weather in 90210?"}]
    
    # We allow the LLM to try calling tools up to 3 times to fix its own errors
    for iteration in range(3):
        response = llm.generate(messages)
        messages.append(response)
        
        if "tool_calls" in response:
            tool_call = response["tool_calls"][0]
            name = tool_call["name"]
            
            # 1. Parse Arguments Safely
            try:
                args = json.loads(tool_call["arguments"])
                logging.info(f"   ⚙️ [AGENT]: Intercepted tool call for '{name}' with args {args}")
                
                # 2. Execute Tool Safely
                if name == "get_weather":
                    result = get_weather(zipcode=args.get("zipcode"))
                    
            except Exception as e:
                # [CRITICAL MITIGATION]: Catch the error and pass it BACK to the LLM
                logging.warning(f"   🚨 [TOOL ERROR]: {e}")
                result = f"Error executing tool: {e}. Please fix your arguments and try again."
                
            # 3. Append the Tool Result (Success or Error) to the context
            messages.append({"role": "tool", "content": result})
            logging.info(f"   📥 [AGENT]: Appended tool observation to context window.")
            
        elif "content" in response:
            # The LLM generated text instead of a tool call
            logging.info(f"\n✅ [FINAL ANSWER]: {response['content']}")
            break

def run_demo():
    print("\n" + "=" * 50)
    print("🚀 TOOL USE AND FUNCTION CALLING")
    print("=" * 50)
    
    run_agent_tool_lifecycle()
    
    print("\n" + "=" * 50)
    print("📈 ARCHITECTURE TAKEAWAY")
    print("=" * 50)
    print("LLMs will frequently hallucinate JSON payloads or use the wrong data types.")
    print("Your Agent framework MUST wrap tool executions in Try/Catch blocks")
    print("and feed the exception stack traces back to the LLM. The LLM is smart")
    print("enough to read the error and correct its own JSON on the next iteration.")

if __name__ == "__main__":
    print("\n=== TOPIC 14-06: TOOL CALLING ===\n")
    run_demo()
