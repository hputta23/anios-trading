import cmd
import os
import sys

# Update path to include parent dir for imports
current_dir = os.path.dirname(os.path.abspath(__file__))
parent_dir = os.path.dirname(current_dir)
sys.path.append(parent_dir)

from phase2_kernel.scheduler.token_scheduler import TokenScheduler, AgentPriority
from phase2_kernel.tool_manager import ToolManager, Intent, FDC3Context
from phase4_interface.orchestrator import AgentOrchestrator

class ANIOSShell(cmd.Cmd):
    intro = 'Welcome to ANIOS Trading Shell. Type help or ? to list commands.\n'
    prompt = '(ANIOS) > '
    
    def __init__(self):
        super().__init__()
        self.scheduler = TokenScheduler()
        self.tool_manager = ToolManager()
        self.orchestrator = AgentOrchestrator()
        
        # Register default tools
        self.tool_manager.register_handler("ShowChart", lambda ctx: print(f"OPENING CHART: {ctx.id}"))

    def do_status(self, arg):
        'Show system status'
        print(f"Scheduler Pending: {self.scheduler.pending_count()}")
        print("System: ONLINE")

    def do_analyze(self, arg):
        'Run the analysis pipeline on a ticker. Usage: analyze AAPL'
        ticker = arg.strip().upper() or "AAPL"
        
        def run_pipeline():
            self.orchestrator.run_flow({"ticker": ticker})
            return "Pipeline Finished"

        # Schedule it
        self.scheduler.spawn_agent("Pipeline_"+ticker, AgentPriority.ANALYST, run_pipeline)
        self.scheduler.run_cycle()

    def do_chart(self, arg):
        'Show chart for ticker. Usage: chart NVDA'
        ticker = arg.strip().upper()
        if not ticker:
            print("Please specify a ticker.")
            return
            
        ctx = FDC3Context(type="fdc3.instrument", id={"ticker": ticker})
        intent = Intent("ShowChart", ctx)
        self.tool_manager.raise_intent(intent)

    def do_exit(self, arg):
        'Exit the shell'
        print("Shutting down ANIOS...")
        return True

if __name__ == '__main__':
    ANIOSShell().cmdloop()
