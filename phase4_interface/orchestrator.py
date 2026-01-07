from typing import Dict, Any, List
import time

class Agent:
    def __init__(self, name: str, role: str):
        self.name = name
        self.role = role

    def run(self, state: Dict[str, Any]) -> Dict[str, Any]:
        """Simulate LLM processing"""
        print(f"[{self.role.upper()}] Processing...")
        time.sleep(0.5)
        return state

class AnalystAgent(Agent):
    def run(self, state: Dict[str, Any]) -> Dict[str, Any]:
        super().run(state)
        # Simulate analyzing news
        state['analysis'] = "Market sentiment is BULLISH based on 5 recent articles."
        print(f"[{self.name}] Output: {state['analysis']}")
        return state

class QuantAgent(Agent):
    def run(self, state: Dict[str, Any]) -> Dict[str, Any]:
        super().run(state)
        # Simulate backtest check
        if "BULLISH" in state.get('analysis', ''):
            state['signal'] = "BUY_SIGNAL"
            state['confidence'] = 0.85
        print(f"[{self.name}] Generated Signal: {state.get('signal')}")
        return state

class RiskAgent(Agent):
    def run(self, state: Dict[str, Any]) -> Dict[str, Any]:
        super().run(state)
        # Check limits
        if state.get('signal') == "BUY_SIGNAL" and state.get('confidence', 0) > 0.8:
            state['approved'] = True
        else:
            state['approved'] = False
        print(f"[{self.name}] Risk Approval: {state['approved']}")
        return state

class ExecutionAgent(Agent):
    def run(self, state: Dict[str, Any]) -> Dict[str, Any]:
        super().run(state)
        if state.get('approved'):
            print(f"[{self.name}] EXECUTING ORDER: BUY AAPL")
            state['order_id'] = "ORD_12345"
        else:
            print(f"[{self.name}] Order skipped.")
        return state

class AgentOrchestrator:
    """
    Simulates LangGraph state machine.
    Analyst -> Quant -> Risk -> Execution
    """
    def __init__(self):
        self.analyst = AnalystAgent("Analyst", "analyst")
        self.quant = QuantAgent("Quant", "quant")
        self.risk = RiskAgent("Risk", "risk")
        self.execution = ExecutionAgent("Executor", "execution")
        
    def run_flow(self, initial_state: Dict[str, Any] = {}):
        print("\n--- Starting Multi-Agent Orchestration ---")
        state = initial_state
        
        # In LangGraph this would be a compiled graph, here it's linear pipeline for demo
        state = self.analyst.run(state)
        state = self.quant.run(state)
        state = self.risk.run(state)
        state = self.execution.run(state)
        
        print("--- Workflow Complete ---")
        return state

# --- Test ---
if __name__ == "__main__":
    orch = AgentOrchestrator()
    orch.run_flow({"ticker": "AAPL"})
