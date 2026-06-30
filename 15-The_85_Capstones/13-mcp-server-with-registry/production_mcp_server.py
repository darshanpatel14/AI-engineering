import logging
import asyncio

# --- PREREQUISITES ---
# pip install mcp fastmcp pydantic
# This acts as a STANDALONE server that ANY agent can connect to.

logging.basicConfig(level=logging.INFO, format='%(message)s')

try:
    from fastmcp import FastMCP
    from pydantic import BaseModel, Field
except ImportError:
    logging.error("Missing libraries! Run: pip install mcp fastmcp pydantic")
    exit()

# ==========================================
# ENTERPRISE COMPONENT 1: INITIALIZE SERVER
# ==========================================
# We initialize an MCP Server. This server will listen on `stdio` (Standard Input/Output).
mcp = FastMCP("Enterprise_Database_Server")

# ==========================================
# ENTERPRISE COMPONENT 2: DEFINE RESOURCES
# ==========================================
# A "Resource" is static data the AI can read to gain context (like reading a file).
@mcp.resource("db://schema")
def get_database_schema() -> str:
    """Provides the AI with the exact SQL tables available to query."""
    # [WORST CASE MITIGATION]: In production, query the live Information Schema here
    # to prevent "Schema Drift" hallucinations.
    return """
    Table: employees
    - id (int)
    - name (varchar)
    - department (varchar)
    - salary (int)
    """

# ==========================================
# ENTERPRISE COMPONENT 3: DEFINE TOOLS
# ==========================================
# Pydantic models strictly validate the JSON-RPC arguments sent by the LLM
class SqlQuery(BaseModel):
    query: str = Field(description="The exact PostgreSQL query to execute.")

@mcp.tool()
def execute_sql_query(payload: SqlQuery) -> str:
    """Executes a Read-Only SQL Query against the database."""
    
    # [WORST CASE MITIGATION]: The Unauthorized stdio Exploit
    # We MUST prevent the AI from running DROP TABLE or INSERT commands!
    if "DROP" in payload.query.upper() or "INSERT" in payload.query.upper() or "UPDATE" in payload.query.upper():
        return "ERROR: Agent is only authorized for SELECT queries. Write privileges denied."
        
    logging.info(f"    [MCP SERVER EXECUTING] -> {payload.query}")
    
    # Mocking a database response
    if "employees" in payload.query.lower():
        return "ID: 1 | Name: Alice | Dept: Engineering | Salary: 150000"
    
    return "Query executed successfully, but 0 rows returned."

# ==========================================
# ENTERPRISE COMPONENT 4: RUN SERVER
# ==========================================
def main():
    """
    Starts the MCP Server on stdio.
    An external Agent (like Claude Desktop or a LangChain script) will run:
    `python production_mcp_server.py` as a subprocess to connect to it!
    """
    logging.info("🚀 [MCP] Starting Model Context Protocol Server on stdio...")
    mcp.run()

if __name__ == "__main__":
    # Note: If you run this script manually in the terminal, it will just hang 
    # waiting for JSON-RPC messages on stdin.
    main()
