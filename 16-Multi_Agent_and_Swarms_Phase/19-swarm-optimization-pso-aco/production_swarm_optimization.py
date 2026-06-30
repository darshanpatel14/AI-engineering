import logging
import random
import time

# --- PREREQUISITES ---
# (Simulating Particle Swarm Optimization - No LLMs required!)

logging.basicConfig(level=logging.INFO, format='%(message)s')

class ParticleAgent:
    def __init__(self, id: int):
        self.id = id
        self.position = random.randint(0, 100) # Current guess
        self.personal_best = self.position
        
    def evaluate(self, target: int):
        # How close are we to the target?
        distance = abs(target - self.position)
        if abs(target - self.position) < abs(target - self.personal_best):
            self.personal_best = self.position
        return distance

def run_pso_demo():
    print("\n" + "=" * 50)
    print("🚀 PARTICLE SWARM OPTIMIZATION (PSO)")
    print("=" * 50)
    
    target_solution = 84
    flock = [ParticleAgent(i) for i in range(5)]
    
    global_best_position = 0
    global_best_distance = 999
    
    logging.info(f"🎯 Target is {target_solution}. Releasing Swarm...")
    
    for epoch in range(4):
        logging.info(f"\n--- EPOCH {epoch+1} ---")
        
        # 1. Evaluate Fitness
        for bird in flock:
            dist = bird.evaluate(target_solution)
            if dist < global_best_distance:
                global_best_distance = dist
                global_best_position = bird.position
                
        logging.info(f"   🌍 Global Best Found So Far: {global_best_position}")
        
        # 2. Update Velocity/Position (Move toward the global best)
        for bird in flock:
            # The bird adjusts its guess based on the flock's success
            bird.position = int((bird.position + global_best_position) / 2)
            # Add some randomness to explore
            bird.position += random.randint(-5, 5)
            
        time.sleep(0.5)

    print("\n" + "=" * 50)
    print("📈 ENGINEERING TAKEAWAY")
    print("=" * 50)
    print("Not all 'Multi-Agent Systems' use LLMs. Classical Swarm Optimization")
    print("(PSO/ACO) uses hundreds of primitive, mathematical agents that follow")
    print("simple rules (like moving toward the best solution found by the group).")
    print("Use these algorithms, not LLMs, for hyperparameter tuning, logistics")
    print("routing, or continuous mathematical optimization.")

if __name__ == "__main__":
    print("\n=== TOPIC 16-19: SWARM OPTIMIZATION ===\n")
    run_pso_demo()
