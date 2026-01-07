# ANIOS Trading System - Manual

## Overview
The ANIOS Trading System is a specialized operating environment for high-frequency trading.
It consists of a low-latency infrastructure layer, a custom kernel for agent management, and a financial logic layer.

## Quick Start (Local Simulation)
Since you are on macOS, you cannot run the kernel patches directly. Use the simulation mode:

```bash
# 1. Install dependencies
pip install yfinance backtrader

# 2. Run the Boot Simulation
python3 simulate_boot.py
```

This will demonstrate the **Token Scheduler**, **Context Manager**, and **Agent Orchestration** working in unison.

## Deployment (Production)
To deploy this on a real high-frequency trading node (e.g., bare metal Linux server):

1. **Transfer Files**: Copy the `aios_trading` directory to your server.
   ```bash
   scp -r aios_trading user@your-server-ip:~/
   ```

2. **Run Installer**:
   ```bash
   ssh user@your-server-ip
   cd aios_trading
   chmod +x deploy_node.sh
   ./deploy_node.sh
   ```

3. **Reboot**: The script installs a Real-Time (PREEMPT_RT) Kernel. You must reboot to boot into it.

## Architecture

| Layer | Component | Status |
|-------|-----------|--------|
| **1. Base** | RT Kernel, DPDK, PTP | ✅ Playbooks Ready |
| **2. Kernel** | Token Scheduler, Context, FDC3 | ✅ Implemented |
| **3. Logic** | Strategy Engine, Data Daemon | ✅ Implemented |
| **4. Shell** | Agent CLI, Orchestrator | ✅ Implemented |

## Files
- `simulate_boot.py`: Verifies system logic locally.
- `deploy_node.sh`: Automates server setup.
- `phase4_interface/shell.py`: Interactive command shell.
