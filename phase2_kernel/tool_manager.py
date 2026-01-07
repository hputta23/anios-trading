from dataclasses import dataclass
from typing import Callable, Dict, Any, Optional

@dataclass
class FDC3Context:
    """Standardized FDC3 Context Object"""
    type: str
    name: Optional[str] = None
    id: Optional[Dict[str, str]] = None
    
@dataclass
class Intent:
    """Represents a desired action (System Call)"""
    intent: str
    context: FDC3Context

class ToolManager:
    """
    AIOS System Call Interface.
    Maps high-level intents (ViewChart, ExecuteTrade) to specific handlers.
    """
    def __init__(self):
        self._intent_handlers: Dict[str, Callable] = {}

    def register_handler(self, intent: str, handler: Callable):
        """Register a 'syscall' handler"""
        print(f"[KERNEL] Registering Syscall: {intent}")
        self._intent_handlers[intent] = handler

    def raise_intent(self, intent_request: Intent):
        """Trigger a system call from an Agent"""
        handler = self._intent_handlers.get(intent_request.intent)
        
        if not handler:
            print(f"[KERNEL] ERROR: specific intent '{intent_request.intent}' not found.")
            return None
            
        print(f"[KERNEL] SYSCALL: {intent_request.intent} | Context: {intent_request.context}")
        return handler(intent_request.context)

# --- Standard System Calls ---
def syscall_view_chart(context: FDC3Context):
    ticker = context.id.get("ticker")
    return f"DISPLAY_CHART({ticker})"

def syscall_execute_trade(context: FDC3Context):
    ticker = context.id.get("ticker")
    amount = context.id.get("amount")
    return f"ORDER_SENT({ticker}, {amount})"

# --- Test ---
if __name__ == "__main__":
    tm = ToolManager()
    
    # Bootstrapping System Calls
    tm.register_handler("ViewChart", syscall_view_chart)
    tm.register_handler("ExecuteTrade", syscall_execute_trade)
    
    # 1. Analyst Agent wants to see a chart
    ctx_chart = FDC3Context(type="fdc3.instrument", id={"ticker": "NVDA"})
    intent_1 = Intent("ViewChart", ctx_chart)
    response_1 = tm.raise_intent(intent_1)
    print(f"Result: {response_1}")
    
    # 2. Execution Agent places a trade
    ctx_trade = FDC3Context(type="fdc3.order", id={"ticker": "NVDA", "amount": "100"})
    intent_2 = Intent("ExecuteTrade", ctx_trade)
    response_2 = tm.raise_intent(intent_2)
    print(f"Result: {response_2}")
