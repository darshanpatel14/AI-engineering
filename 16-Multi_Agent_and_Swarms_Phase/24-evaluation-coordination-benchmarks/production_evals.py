import logging
import time

# --- PREREQUISITES ---
# (Simulating a CI/CD Evaluation Pipeline for a Multi-Agent Swarm)

logging.basicConfig(level=logging.INFO, format='%(message)s')

class MockSwarm:
    def __init__(self, simulate_failure: bool = False):
        self.simulate_failure = simulate_failure
        
    def execute(self, user_intent: str):
        time.sleep(0.5)
        # Simulating Swarm execution (Routing -> Planning -> Execution -> QA)
        if self.simulate_failure and "refund" in user_intent:
            return "ERROR: Routing Failed. Sent to Tech Support instead of Billing."
        
        if "password" in user_intent:
            return "SUCCESS: Password Reset Link Sent."
        elif "refund" in user_intent:
            return "SUCCESS: Refund Processed."
        return "UNKNOWN INTENT"

class SwarmEvaluator:
    def run_test_suite(self, swarm: MockSwarm, test_cases: list):
        logging.info("   🧪 [EVALUATOR]: Booting Swarm Test Suite...")
        
        passed = 0
        failed = 0
        
        for idx, test in enumerate(test_cases):
            logging.info(f"\n      -> Running Test {idx+1}: '{test['input']}'")
            
            result = swarm.execute(test["input"])
            
            # Assertion
            if test["expected_keyword"] in result:
                logging.info("         ✅ PASS")
                passed += 1
            else:
                logging.error(f"         ❌ FAIL. Expected '{test['expected_keyword']}', got '{result}'")
                failed += 1
                
        logging.info(f"\n   📊 [EVAL RESULTS]: {passed}/{len(test_cases)} Passed.")
        
        # CI/CD Threshold
        if failed > 0:
            logging.critical("   🚨 [CI/CD]: Pipeline FAILED. Do not deploy Swarm.")
        else:
            logging.info("   🚀 [CI/CD]: Pipeline PASSED. Safe to deploy.")

def run_evals_demo():
    print("\n" + "=" * 50)
    print("🚀 EVALUATION & BENCHMARKS (CI/CD)")
    print("=" * 50)
    
    test_cases = [
        {"input": "I forgot my password.", "expected_keyword": "SUCCESS: Password"},
        {"input": "Please refund my last order.", "expected_keyword": "SUCCESS: Refund"}
    ]
    
    # 1. Test a healthy Swarm
    logging.info("▶️ [SCENARIO 1: Testing a Healthy Swarm (e.g., GPT-4)]")
    healthy_swarm = MockSwarm(simulate_failure=False)
    evaluator = SwarmEvaluator()
    evaluator.run_test_suite(healthy_swarm, test_cases)
    
    print("\n" + "-" * 50 + "\n")
    
    # 2. Test a degraded Swarm (e.g., Model update broke the routing prompt)
    logging.info("▶️ [SCENARIO 2: Testing a Degraded Swarm (Silent Failure)]")
    degraded_swarm = MockSwarm(simulate_failure=True)
    evaluator.run_test_suite(degraded_swarm, test_cases)

    print("\n" + "=" * 50)
    print("📈 ENGINEERING TAKEAWAY")
    print("=" * 50)
    print("LLM Providers update their models silently. A prompt that routed perfectly")
    print("in June might break in August. You cannot deploy a Multi-Agent Swarm")
    print("without a CI/CD Evaluation Pipeline. You must run dozens of simulated")
    print("conversations against your Swarm nightly and assert that the final outputs")
    print("match your baselines to catch silent degradations before your users do.")

if __name__ == "__main__":
    print("\n=== TOPIC 16-24: EVALUATIONS ===\n")
    run_evals_demo()
