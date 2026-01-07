from dataclasses import dataclass, field
from enum import IntEnum
from typing import List, Optional, Callable, Dict
import time
import heapq

class AgentPriority(IntEnum):
    CRITICAL = 0    # Risk Management, Stop Loss
    EXECUTION = 1   # Trade Placement
    ANALYST = 2     # Data Analysis, Signal Generation
    BACKGROUND = 3  # News Scraping, Log Archival

@dataclass(order=True)
class AgentProcess:
    priority: int
    process_id: str = field(compare=False)
    name: str = field(compare=False)
    callback: Callable = field(compare=False)
    tokens_required: int = field(compare=False, default=100)
    
    def __post_init__(self):
        self.created_at = time.time()

class TokenScheduler:
    """
    Simulates an OS Scheduler for AI Agents.
    Manages execution order based on priority levels.
    """
    def __init__(self):
        self._queue = []
        self._running_agents: Dict[str, AgentProcess] = {}
        self.lock = False # Simplified logic for single-threaded simulation

    def spawn_agent(self, name: str, priority: AgentPriority, callback: Callable, tokens: int = 100) -> str:
        """Create a new 'Process' (Agent)"""
        pid = f"pid_{int(time.time()*1000)}_{name}"
        agent = AgentProcess(priority=priority.value, process_id=pid, name=name, callback=callback, tokens_required=tokens)
        heapq.heappush(self._queue, agent)
        print(f"[KERNEL] Spawning Agent: {name} (PID: {pid}) | Priority: {AgentPriority(agent.priority).name}")
        return pid

    def run_cycle(self):
        """Execute the highest priority agent."""
        if not self._queue:
            return

        # Context Switch
        current_agent: AgentProcess = heapq.heappop(self._queue)
        
        print(f"--- [CONTEXT SWITCH] Switching to {current_agent.name} ---")
        start_time = time.perf_counter()
        
        try:
            # "Execute" the agent's logic
            # In a real system, this would allocate LLM tokens or GPU time
            result = current_agent.callback()
            print(f"[KERNEL] Process {current_agent.name} Output: {result}")
        except Exception as e:
            print(f"[KERNEL] Process {current_agent.name} CRASHED: {e}")
        
        duration = (time.perf_counter() - start_time) * 1000
        print(f"[KERNEL] Process {current_agent.name} finished in {duration:.2f}ms")

    def pending_count(self):
        return len(self._queue)

# --- Test / Example Usage ---
if __name__ == "__main__":
    scheduler = TokenScheduler()

    def risk_check():
        return "RISK CHECK: All clear."

    def trade_exec():
        return "EXECUTION: Buying AAPL."

    def news_scrape():
        return "NEWS: Fetched 5 articles."

    # Add agents out of order
    scheduler.spawn_agent("NewsScraper", AgentPriority.BACKGROUND, news_scrape)
    scheduler.spawn_agent("RiskGuardian", AgentPriority.CRITICAL, risk_check)
    scheduler.spawn_agent("TradeExecutor", AgentPriority.EXECUTION, trade_exec)

    print("\n--- Starting Scheduler Loop ---")
    while scheduler.pending_count() > 0:
        scheduler.run_cycle()
        time.sleep(0.1)
