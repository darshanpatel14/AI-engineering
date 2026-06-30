import logging

# --- PREREQUISITES ---
# (We simulate an Agent SDK equipping modular 'Skills')

logging.basicConfig(level=logging.INFO, format='%(message)s')

class SkillBundle:
    def __init__(self, name: str, prompt_injection: str, tools: list):
        self.name = name
        self.prompt_injection = prompt_injection
        self.tools = tools

class AgentSDK:
    """An empty shell that becomes smart when equipped with Skills."""
    def __init__(self, name: str):
        self.name = name
        self.system_prompt = f"You are {name}."
        self.available_tools = []
        self.equipped_skills = []
        
    def equip(self, skill: SkillBundle):
        logging.info(f"   ⚙️ [{self.name}]: Equipping Skill -> {skill.name}")
        self.equipped_skills.append(skill.name)
        # 1. Merge the Skill's prompt into the Agent's brain
        self.system_prompt += f"\n{skill.prompt_injection}"
        # 2. Give the Agent the Skill's tools
        self.available_tools.extend(skill.tools)
        
    def print_agent_state(self):
        logging.info(f"\n   🤖 Agent '{self.name}' Status:")
        logging.info(f"      - Skills: {self.equipped_skills}")
        logging.info(f"      - Brain: '{self.system_prompt}'")
        logging.info(f"      - Tools: {self.available_tools}\n")

def run_skills_demo():
    print("\n" + "=" * 50)
    print("🚀 SKILLS AND AGENT SDKs")
    print("=" * 50)
    
    # Define modular skills (These can be reused across projects)
    git_skill = SkillBundle(
        name="GitMaster",
        prompt_injection="You are a senior Git administrator. Never force push.",
        tools=["git_commit", "git_push", "git_checkout"]
    )
    
    python_skill = SkillBundle(
        name="PythonExec",
        prompt_injection="Write python code and execute it in the sandbox.",
        tools=["run_python_script", "pip_install"]
    )
    
    # 1. Build a Coder Agent
    coder = AgentSDK("DevBot")
    coder.equip(python_skill)
    coder.print_agent_state()
    
    # 2. Build a DevOps Agent
    devops = AgentSDK("OpsBot")
    devops.equip(git_skill)
    devops.equip(python_skill) # Composability!
    devops.print_agent_state()

    print("\n" + "=" * 50)
    print("📈 ENGINEERING TAKEAWAY")
    print("=" * 50)
    print("Don't hardcode system prompts and tools directly into your Agent logic.")
    print("Package them into modular 'Skills'. This allows you to compose complex")
    print("Multi-Agent systems easily by just mixing and matching predefined Skills")
    print("using standard frameworks like LangGraph or Vercel AI SDK.")

if __name__ == "__main__":
    print("\n=== TOPIC 13-22: SKILLS AND SDKs ===\n")
    run_skills_demo()
