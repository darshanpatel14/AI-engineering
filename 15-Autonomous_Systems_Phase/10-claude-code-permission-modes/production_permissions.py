import logging

# --- PREREQUISITES ---
# (Simulating Claude Code's Tiered Permission Modes)

logging.basicConfig(level=logging.INFO, format='%(message)s')

class PermissionEnforcer:
    def __init__(self, mode: str):
        # Modes: "INTERACTIVE", "AUTO", "YOLO"
        self.mode = mode
        
    def execute_command(self, command: str):
        logging.info(f"   🤖 [AGENT]: Requesting execution: '{command}'")
        
        # 1. YOLO Mode (No checks)
        if self.mode == "YOLO":
            logging.warning("      ⚠️ [YOLO MODE]: Executing blindly...")
            return True
            
        # 2. Interactive Mode (Ask for everything)
        if self.mode == "INTERACTIVE":
            logging.info("      ✋ [INTERACTIVE]: Pausing. Requires human 'Y/N' to execute.")
            return False
            
        # 3. Auto Mode (The Sweet Spot)
        if self.mode == "AUTO":
            destructive_keywords = ["rm", "drop", "publish", "push", "sudo"]
            
            if any(keyword in command for keyword in destructive_keywords):
                logging.error("      🚨 [AUTO MODE]: Destructive command intercepted!")
                logging.error("      🚨 Pausing for Human Override.")
                return False
            else:
                logging.info("      ✅ [AUTO MODE]: Safe command (e.g., read/test). Executing automatically.")
                return True

def run_permissions_demo():
    print("\n" + "=" * 50)
    print("🚀 CLAUDE CODE PERMISSION MODES")
    print("=" * 50)
    
    logging.info("▶️ [SCENARIO 1: AUTO MODE]")
    auto_enforcer = PermissionEnforcer(mode="AUTO")
    
    # Safe command
    auto_enforcer.execute_command("npm run test")
    
    print("")
    # Destructive command
    auto_enforcer.execute_command("git push origin main --force")
    
    print("\n" + "=" * 50)
    print("📈 ENGINEERING TAKEAWAY")
    print("=" * 50)
    print("You cannot give an Autonomous Agent unrestricted access to Bash. You must")
    print("implement a Command Interceptor. The most practical approach is 'Auto Mode',")
    print("where the Agent is allowed to read files and run tests freely to maintain")
    print("speed, but is physically blocked and requires human permission the moment")
    print("it tries to delete a file, push code, or modify system states.")

if __name__ == "__main__":
    print("\n=== TOPIC 15-10: PERMISSION MODES ===\n")
    run_permissions_demo()
