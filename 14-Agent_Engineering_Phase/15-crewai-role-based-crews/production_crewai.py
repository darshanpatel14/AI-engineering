import logging
import time

# --- PREREQUISITES ---
# (We simulate the CrewAI Role-Based architecture)

logging.basicConfig(level=logging.INFO, format='%(message)s')

class SimulatedAgent:
    def __init__(self, role: str, goal: str):
        self.role = role
        self.goal = goal
        logging.info(f"   👔 [HIRED]: {self.role} (Goal: {self.goal})")

class SimulatedTask:
    def __init__(self, description: str, agent: SimulatedAgent, context=None):
        self.description = description
        self.agent = agent
        self.context = context

class SimulatedCrew:
    def __init__(self, agents: list, tasks: list):
        self.agents = agents
        self.tasks = tasks
        
    def kickoff(self):
        logging.info("\n   🚀 [CREW]: Kicking off operations...")
        
        results = {}
        for i, task in enumerate(self.tasks):
            time.sleep(1)
            logging.info(f"\n      ▶️ [TASK {i+1} START]: {task.description}")
            logging.info(f"      ▶️ [ASSIGNED TO]: {task.agent.role}")
            
            # If this task depends on a previous one, inject the context!
            if task.context:
                logging.info(f"      📥 [CONTEXT INJECTED]: Reading results from Task {task.context}")
                
            # Simulate the work
            output = f"Result of {task.description}"
            results[i+1] = output
            logging.info(f"      ✅ [TASK {i+1} COMPLETE]")
            
        logging.info("\n   🏆 [CREW]: All tasks completed successfully.")
        return results

def run_crewai_demo():
    print("\n" + "=" * 50)
    print("🚀 CREWAI (ROLE-BASED CREWS)")
    print("=" * 50)
    
    # 1. Define the Employees (Agents)
    researcher = SimulatedAgent(role="Senior Data Analyst", goal="Find accurate statistics.")
    writer = SimulatedAgent(role="Content Strategist", goal="Write engaging blog posts.")
    
    # 2. Define the Work (Tasks)
    task_1 = SimulatedTask(description="Research AI market size in 2024.", agent=researcher)
    # Task 2 explicitly depends on Task 1!
    task_2 = SimulatedTask(description="Write a blog post about the research.", agent=writer, context=1)
    
    # 3. Form the Crew and execute
    my_crew = SimulatedCrew(agents=[researcher, writer], tasks=[task_1, task_2])
    my_crew.kickoff()

    print("\n" + "=" * 50)
    print("📈 ENGINEERING TAKEAWAY")
    print("=" * 50)
    print("CrewAI abstracts away graphs, nodes, edges, and loops. You simply write")
    print("Markdown prompts describing 'Roles' (who the Agent is) and 'Tasks' (what")
    print("they need to do). The framework automatically handles the orchestrator")
    print("logic to pass the context from the Researcher to the Writer. It is the")
    print("fastest way to build multi-agent systems, though less customizable than LangGraph.")

if __name__ == "__main__":
    print("\n=== TOPIC 14-15: CREWAI ===\n")
    run_crewai_demo()
