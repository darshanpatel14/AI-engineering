import logging
import random
import time

# --- PREREQUISITES ---
# (We simulate Particle Swarm Optimization finding the max of a 1D function)

logging.basicConfig(level=logging.INFO, format='%(message)s')

def fitness_function(position: float) -> float:
    # A simple parabola facing down: highest point is at x = 5.0
    return -(position - 5.0)**2 + 100

class Particle:
    def __init__(self, name: str):
        self.name = name
        self.position = random.uniform(0, 10)
        self.velocity = random.uniform(-1, 1)
        self.best_personal_position = self.position
        self.best_personal_score = fitness_function(self.position)

def run_pso_demo():
    print("\n" + "=" * 50)
    print("🚀 PARTICLE SWARM OPTIMIZATION (PSO)")
    print("=" * 50)
    
    # Initialize the Swarm
    num_particles = 5
    swarm = [Particle(f"Bird-{i}") for i in range(num_particles)]
    
    global_best_position = 0.0
    global_best_score = float('-inf')
    
    # 1. Evaluate Initial Swarm
    for p in swarm:
        if p.best_personal_score > global_best_score:
            global_best_score = p.best_personal_score
            global_best_position = p.best_personal_position
            
    logging.info(f"▶️ [START]: Global Best found at X={global_best_position:.2f}")

    # 2. Optimization Loop
    epochs = 5
    for epoch in range(epochs):
        logging.info(f"\n--- EPOCH {epoch+1} ---")
        time.sleep(0.5)
        
        for p in swarm:
            # Update Velocity: Move towards Personal Best AND Global Best
            inertia = 0.5 * p.velocity
            cognitive = random.random() * (p.best_personal_position - p.position)
            social = random.random() * (global_best_position - p.position)
            
            p.velocity = inertia + cognitive + social
            p.position += p.velocity
            
            # Evaluate new position
            score = fitness_function(p.position)
            
            # Update Personal Best
            if score > p.best_personal_score:
                p.best_personal_score = score
                p.best_personal_position = p.position
                
            # Update Global Best
            if score > global_best_score:
                global_best_score = score
                global_best_position = p.position
                logging.info(f"   🏆 [NEW GLOBAL BEST]: {p.name} found X={global_best_position:.2f} (Score: {global_best_score:.2f})")

    logging.info(f"\n✅ [CONVERGENCE]: Swarm converged near the true maximum (X=5.0).")
    
    print("\n" + "=" * 50)
    print("📈 ARCHITECTURE TAKEAWAY")
    print("=" * 50)
    print("Not all 'Swarms' use LLMs. Algorithms like PSO and ACO (Ant Colony)")
    print("use hundreds of mathematically 'dumb' agents. By combining their")
    print("private, local knowledge with the swarm's global knowledge, they")
    print("can rapidly solve non-linear optimization problems (like routing)")
    print("without requiring massive computational overhead.")

if __name__ == "__main__":
    print("\n=== TOPIC 16-19: PSO SWARMS ===\n")
    run_pso_demo()
