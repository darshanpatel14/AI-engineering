import logging
import ast
import subprocess

# --- PREREQUISITES ---
# pip install langchain langchain-community
# Ollama running locally: `ollama run llama3.2:1b`

logging.basicConfig(level=logging.INFO, format='%(message)s')

try:
    from langchain_core.tools import tool
    from langchain_community.chat_models import ChatOllama
    from langchain.agents import AgentExecutor, create_tool_calling_agent
    from langchain_core.prompts import ChatPromptTemplate
except ImportError:
    logging.error("Missing libraries! Run: pip install langchain langchain-community")
    exit()

# ==========================================
# ENTERPRISE COMPONENT 1: AST VALIDATOR
# ==========================================
@tool
def validate_python_syntax(code: str) -> str:
    """
    Parses the provided Python code into an Abstract Syntax Tree (AST).
    If it passes, the syntax is guaranteed to be 100% valid.
    If it fails, returns the exact line number of the syntax error.
    ALWAYS run this before saving migrated code.
    """
    logging.info("    [TOOL] Validating AST Syntax...")
    try:
        ast.parse(code)
        return "SUCCESS: Code syntax is perfectly valid."
    except SyntaxError as e:
        return f"SYNTAX ERROR on line {e.lineno}: {e.msg}\nCode text: {e.text}"

# ==========================================
# ENTERPRISE COMPONENT 2: TEST RUNNER
# ==========================================
@tool
def run_unit_tests(code: str, test_code: str) -> str:
    """
    Writes the migrated code and the test code to temporary files,
    runs pytest, and returns the output.
    """
    logging.info("    [TOOL] Running Unit Tests...")
    
    # [WORST CASE MITIGATION]: Never overwrite the original file! 
    # We use temporary files to ensure we don't destroy the legacy codebase.
    with open("temp_migrated.py", "w") as f:
        f.write(code)
        
    with open("temp_test.py", "w") as f:
        # We inject the import statement so the test file can find the migrated code
        f.write("from temp_migrated import *\n" + test_code)
        
    try:
        # Using pytest. If it exits with 0, tests passed.
        result = subprocess.run(["pytest", "temp_test.py"], capture_output=True, text=True, timeout=10)
        if result.returncode == 0:
            return "SUCCESS: All unit tests passed!"
        else:
            return f"TEST FAILED. Traceback:\n{result.stdout}\n{result.stderr}"
    except Exception as e:
        return f"CRITICAL ERROR running tests: {e}"

tools = [validate_python_syntax, run_unit_tests]

# ==========================================
# ENTERPRISE COMPONENT 3: MIGRATION LOOP
# ==========================================
def migrate_legacy_code(legacy_code: str, unit_tests: str):
    """Initializes the Agent to migrate Python 2 to Python 3."""
    logging.info(f"🔄 [MIGRATION STARTING] Migrating legacy code...")
    
    llm = ChatOllama(model="llama3.2:1b", temperature=0) # Temp 0 for strict coding
    
    system_prompt = (
        "You are an expert Python Migration Engineer. "
        "Your task is to upgrade Python 2 code to Python 3. "
        "Step 1: Translate the code. "
        "Step 2: Validate the translated code using the `validate_python_syntax` tool. "
        "Step 3: If syntax is valid, run the tests using the `run_unit_tests` tool. "
        "Step 4: If tests fail, rewrite the code and try again. "
        "When everything passes, output the final Python 3 code."
    )
    
    prompt = ChatPromptTemplate.from_messages([
        ("system", system_prompt),
        ("human", "Legacy Code:\n{legacy_code}\n\nUnit Tests:\n{tests}"),
        ("placeholder", "{agent_scratchpad}"),
    ])
    
    agent = create_tool_calling_agent(llm, tools, prompt)
    agent_executor = AgentExecutor(agent=agent, tools=tools, verbose=True, max_iterations=5)
    
    try:
        response = agent_executor.invoke({
            "legacy_code": legacy_code,
            "tests": unit_tests
        })
        
        print("\n" + "="*50)
        print("🚀 MIGRATION COMPLETE: FINAL PYTHON 3 CODE")
        print("="*50)
        print(response["output"])
    except Exception as e:
        logging.error(f"Migration Agent failed: {e}")

if __name__ == "__main__":
    print("\n=== PROJECT 09: CODE MIGRATION AGENT ===\n")
    
    # Notice the Python 2 print statement without parentheses!
    python2_legacy_code = """
def greet_user(name):
    print "Hello, " + name
    return True
"""

    python3_unit_tests = """
def test_greet_user():
    assert greet_user("Alice") == True
"""

    migrate_legacy_code(python2_legacy_code, python3_unit_tests)
