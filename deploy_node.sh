#!/bin/bash
set -e

echo "================================================="
echo "   ANIOS TRADING NODE - DEPLOYMENT SCRIPT"
echo "================================================="
echo "Target OS: Ubuntu 22.04 / Debian 12"
echo "Requirements: Root Access, internet connection"
echo "================================================="

# 1. Update System
echo "[1/5] Updating System Packages..."
sudo apt update && sudo apt upgrade -y
sudo apt install -y ansible git python3-pip python3-venv docker.io docker-compose

# 2. Setup Project Structure
echo "[2/5] Setting up Directory Structure..."
mkdir -p ~/aios_trading
cd ~/aios_trading

# (In real scenario, we'd clone the repo here)
# git clone <your-repo-url> .

# 3. Run Ansible Playbooks (Kernel & Network)
echo "[3/5] Running Infrastructure Configuration (Ansible)..."
if [ -d "phase1_infra/ansible" ]; then
    cd phase1_infra/ansible
    # Install ansible requirements if any
    # ansbile-galaxy install ...
    
    # Run Playbooks locally
    echo " > Initializing Kernel Patching..."
    sudo ansible-playbook playbook_kernel.yml -i "localhost," -c local
    
    echo " > Configuring Network & Time..."
    sudo ansible-playbook playbook_network.yml -i "localhost," -c local
    sudo ansible-playbook playbook_time.yml -i "localhost," -c local
    
    cd ../..
else
    echo "WARNING: Ansible directory not found. Skipping infra tuning."
fi

# 4. Start Docker Services (Milvus)
echo "[4/5] Starting Data Layer (Milvus)..."
if [ -d "phase3_logic" ]; then
    cd phase3_logic
    sudo docker-compose up -d
    cd ..
else
    echo "WARNING: Phase 3 logic directory not found."
fi

# 5. Application Setup
echo "[5/5] Installing Python Dependencies..."
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt || pip install yfinance backtrader pandas numpy

echo "================================================="
echo "   DEPLOYMENT COMPLETE"
echo "================================================="
echo "Recommended Next Steps:"
echo "1. Reboot the server to load the Real-Time Kernel."
echo "2. Verify PTP sync: sudo systemctl status ptp4l"
echo "3. Activate environment: source venv/bin/activate"
echo "4. Launch Shell: python3 phase4_interface/shell.py"
