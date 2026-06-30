import logging

# --- PREREQUISITES ---
# (Simulating the Blackboard Pattern for Shared State)

logging.basicConfig(level=logging.INFO, format='%(message)s')

class Blackboard:
    """The central shared memory for all agents."""
    def __init__(self):
        self.state = {}
        
    def write(self, key: str, value: str):
        logging.info(f"   🖍️ [BLACKBOARD]: Value written -> {key}: {value}")
        self.state[key] = value
        
    def read(self, key: str):
        return self.state.get(key, None)

class ResearchAgent:
    def __init__(self, blackboard: Blackboard):
        self.bb = blackboard
        
    def run(self):
        logging.info("   🔍 [RESEARCHER]: Finding the user's location...")
        # Simulating research...
        location = "New York, USA"
        self.bb.write("user_location", location)

class WeatherAgent:
    def __init__(self, blackboard: Blackboard):
        self.bb = blackboard
        
    def run(self):
        logging.info("   ☁️ [WEATHER AGENT]: Checking the blackboard...")
        location = self.bb.read("user_location")
        
        if location:
            logging.info(f"   ☁️ [WEATHER AGENT]: I see the location is {location}. Fetching weather...")
            self.bb.write("weather_data", "Sunny, 75F")
        else:
            logging.error("   ☁️ [WEATHER AGENT]: I don't know the location!")

def run_blackboard_demo():
    print("\n" + "=" * 50)
    print("🚀 SHARED MEMORY (THE BLACKBOARD)")
    print("=" * 50)
    
    board = Blackboard()
    
    # 1. Researcher does their job and posts it to the board
    researcher = ResearchAgent(board)
    researcher.run()
    
    print("")
    
    # 2. Weather Agent reads the board independently
    weather_agent = WeatherAgent(board)
    weather_agent.run()
    
    print("")
    logging.info(f"   📊 [FINAL GLOBAL STATE]: {board.state}")

    print("\n" + "=" * 50)
    print("📈 ENGINEERING TAKEAWAY")
    print("=" * 50)
    print("Do not force Agents to pass 50 variables through direct messages.")
    print("Implement a 'Blackboard' (Global State object). Every Agent is given")
    print("read/write access to this state. This decouples your agents perfectly,")
    print("allowing you to easily swap out a 'WeatherAgent' for a 'TrafficAgent'")
    print("without having to rewrite the 'ResearchAgent's code.")

if __name__ == "__main__":
    print("\n=== TOPIC 16-13: THE BLACKBOARD ===\n")
    run_blackboard_demo()
