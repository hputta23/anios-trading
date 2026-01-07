import json
import os
import pickle
import time
from typing import Dict, Any, Optional

class ContextManager:
    """
    Simulates Virtual Memory Management for AI Agents.
    Snapshots active memory (context) to disk to free up resources.
    """
    def __init__(self, storage_path: str = "./nvme_swap"):
        self.storage_path = storage_path
        self.active_contexts: Dict[str, Dict[str, Any]] = {}
        
        if not os.path.exists(self.storage_path):
            os.makedirs(self.storage_path)

    def save_context(self, agent_id: str, context_data: Dict[str, Any]):
        """Persist agent state to disk (Simulated 'Swap Out')"""
        start_time = time.perf_counter()
        
        # In a real scenario, this would be highly optimized binary format
        # We use pickle here for Python object support
        file_path = os.path.join(self.storage_path, f"{agent_id}.ctx")
        with open(file_path, "wb") as f:
            pickle.dump(context_data, f)
            
        duration = (time.perf_counter() - start_time) * 1000
        # In mock mode, we keep it in memory too for speed, but 'swapped' flag is set
        print(f"[MEMORY] Swapped OUT Agent {agent_id} to {file_path} ({duration:.4f}ms)")
        
        # Remove from active memory to simulate freeing RAM
        if agent_id in self.active_contexts:
            del self.active_contexts[agent_id]

    def load_context(self, agent_id: str) -> Dict[str, Any]:
        """Restore agent state from disk (Simulated 'Page Fault')"""
        start_time = time.perf_counter()
        file_path = os.path.join(self.storage_path, f"{agent_id}.ctx")
        
        if not os.path.exists(file_path):
            print(f"[MEMORY] CRITICAL: Page Fault! Context for {agent_id} not found.")
            return {}
            
        with open(file_path, "rb") as f:
            data = pickle.load(f)
            
        self.active_contexts[agent_id] = data
        
        duration = (time.perf_counter() - start_time) * 1000
        print(f"[MEMORY] Swapped IN Agent {agent_id} from Disk ({duration:.4f}ms)")
        return data

    def update_live_context(self, agent_id: str, key: str, value: Any):
        """Update context in 'RAM'"""
        if agent_id not in self.active_contexts:
            self.active_contexts[agent_id] = {}
        self.active_contexts[agent_id][key] = value

# --- Test ---
if __name__ == "__main__":
    cm = ContextManager()
    
    agent_id = "analyst_agent_01"
    
    # 1. Agent runs and builds memory
    print(f"--- Agent {agent_id} Running ---")
    cm.update_live_context(agent_id, "last_price", 150.25)
    cm.update_live_context(agent_id, "sentiment", "BULLISH")
    cm.update_live_context(agent_id, "history", [148, 149, 150])
    
    # 2. Scheduler decides to swap out this agent
    cm.save_context(agent_id, cm.active_contexts[agent_id])
    
    # 3. Time passes... another agent runs
    time.sleep(1)
    
    # 4. Agent is scheduled again, restore memory
    print(f"--- Agent {agent_id} Resuming ---")
    memory = cm.load_context(agent_id)
    print(f"Restored Memory: {memory}")
