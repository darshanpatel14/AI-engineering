import logging
import random
import time

# --- PREREQUISITES ---
# (Simulating Evolutionary Coding / AlphaEvolve)

logging.basicConfig(level=logging.INFO, format='%(message)s')

class EvolutionaryAgent:
    def mutate_code(self, base_logic: str, count: int):
        """Simulates an LLM generating N variations of a script."""
        logging.info(f"   🧬 [MUTATION]: Generating {count} variations of the code...")
        population = []
        for i in range(count):
            # We simulate generating code with random "speed" and "bugs"
            has_bug = random.choice([True, False, False, False]) # 25% chance of syntax error
            speed = random.randint(10, 100) # Lower is faster
            population.append({"id": i, "has_bug": has_bug, "execution_time_ms": speed})
        return population

    def natural_selection(self, population: list):
        """The Compiler acts as Natural Selection."""
        logging.info("   ⚡ [EVALUATION]: Compiling and running tests on all variants...")
        survivors = []
        for variant in population:
            if not variant["has_bug"]:
                survivors.append(variant)
                
        logging.info(f"      -> {len(population) - len(survivors)} died due to syntax errors.")
        logging.info(f"      -> {len(survivors)} survived.")
        return survivors
        
    def select_fittest(self, survivors: list):
        """Find the most optimal code based on the Fitness Function (Speed)."""
        logging.info("   🏆 [FITNESS]: Finding the fastest code...")
        # Sort by execution time (ascending)
        survivors.sort(key=lambda x: x["execution_time_ms"])
        winner = survivors[0]
        logging.info(f"      -> Winner is Variant #{winner['id']} (Time: {winner['execution_time_ms']}ms)")
        return winner

def run_evolution_demo():
    print("\n" + "=" * 50)
    print("🚀 ALPHAEVOLVE (EVOLUTIONARY CODING)")
    print("=" * 50)
    
    agent = EvolutionaryAgent()
    
    logging.info("▶️ [GENERATION 1]")
    # 1. Mutate
    pop_1 = agent.mutate_code("function sort()", count=10)
    
    # 2. Select
    survivors_1 = agent.natural_selection(pop_1)
    
    # 3. Score
    winner_1 = agent.select_fittest(survivors_1)
    
    logging.info("\n▶️ [GENERATION 2: Mutating the Winner]")
    # 4. Mutate the winner
    pop_2 = agent.mutate_code(f"function sort_v2_based_on_{winner_1['id']}()", count=10)
    survivors_2 = agent.natural_selection(pop_2)
    winner_2 = agent.select_fittest(survivors_2)

    print("\n" + "=" * 50)
    print("📈 ENGINEERING TAKEAWAY")
    print("=" * 50)
    print("For highly algorithmic tasks (like competitive programming or optimizing")
    print("a database query), don't just ask the LLM for one answer. Ask it for 100")
    print("slightly different answers. Compile them all in a Sandbox. Discard the")
    print("ones that crash. Time the ones that survive, and keep the fastest one.")
    print("This 'Evolutionary' approach powers Google's AlphaCode.")

if __name__ == "__main__":
    print("\n=== TOPIC 15-03: ALPHAEVOLVE ===\n")
    run_evolution_demo()
