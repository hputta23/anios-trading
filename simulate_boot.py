import time
import sys
import os

# Update path
sys.path.append(os.getcwd())

from phase2_kernel.scheduler.token_scheduler import TokenScheduler, AgentPriority
from phase2_kernel.context.context_manager import ContextManager
from phase2_kernel.tool_manager import ToolManager, Intent, FDC3Context
from phase4_interface.orchestrator import AgentOrchestrator

def boot_sequence():
    print("=========================================")
    print("      ANIOS TRADING KERNEL - BOOT")
    print("=========================================")
    
    # 1. Initialize Kernel Components
    print("[INIT] Starting Token Scheduler...")
    scheduler = TokenScheduler()
    time.sleep(0.2)
    
    print("[INIT] Mounting Virtual Memory (Context Manager)...")
    context_mgr = ContextManager("./nvme_swap")
    time.sleep(0.2)
    
    print("[INIT] Loading System Calls (Tool Manager)...")
    tools = ToolManager()
    tools.register_handler("ViewChart", lambda ctx: f"[SYSCALL] Displaying Chart for {ctx.id.get('ticker')}")
    tools.register_handler("ExecuteTrade", lambda ctx: f"[SYSCALL] Placed Order: {ctx.id}")
    time.sleep(0.2)
    
    print("[INIT] Kernel Ready. Starting User Space Orchestrator...")
    orchestrator = AgentOrchestrator()
    
    print("\n[SYSTEM] --- SIMULATION START ---")
    
    # 2. Simulate User Intent
    target_ticker = "GOOGL"
    print(f"[USER] Intent detected: 'Analyze and trade {target_ticker}'")
    
    # 3. Create 'Process' for the Job
    def trading_job():
        print(f"[JOB] PID {job_pid} Started.")
        
        # A. Analysis
        result_state = orchestrator.run_flow({"ticker": target_ticker})
        
        # B. Check decision
        if result_state.get('order_id'):
            # C. System Call for Trade
            ctx = FDC3Context(type="fdc3.order", id={"ticker": target_ticker, "amount": 50, "order_id": result_state['order_id']})
            intent = Intent("ExecuteTrade", ctx)
            syscall_result = tools.raise_intent(intent)
            print(f"[JOB] System Call Result: {syscall_result}")
            
            # D. Save Context
            context_mgr.save_context(f"job_{target_ticker}", result_state)
            
        return "Job Complete"

    job_pid = scheduler.spawn_agent(f"TradeJob_{target_ticker}", AgentPriority.EXECUTION, trading_job)
    
    # 4. Kernel Execution Loop
    print("[KERNEL] Handing over to Scheduler...")
    while scheduler.pending_count() > 0:
        scheduler.run_cycle()
        time.sleep(0.5)

    print("\n[SYSTEM] Verify Persistence...")
    saved_data = context_mgr.load_context(f"job_{target_ticker}")
    if saved_data:
        print(f"[DISK] Recovered Context: {saved_data.keys()}")
    
    print("=========================================")
    print("      SHUTDOWN COMPLETE")
    print("=========================================")

if __name__ == "__main__":
    boot_sequence()
