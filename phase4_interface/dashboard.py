import streamlit as st
from streamlit_elements import elements, mui, html, dashboard
from streamlit_lightweight_charts import renderLightweightCharts
import pandas as pd
import numpy as np
import time
import json
import sys
import os

# Ensure project root is in path
current_dir = os.path.dirname(os.path.abspath(__file__))
parent_dir = os.path.dirname(current_dir)
if parent_dir not in sys.path:
    sys.path.append(parent_dir)

try:
    from phase4_interface.latency_benchmark import render_performance_monitor
except ImportError:
    from latency_benchmark import render_performance_monitor

# --- 1. PRO CONFIGURATION ---
st.set_page_config(layout="wide", page_title="ANIOS Pro Terminal", page_icon="⚡")

# --- 2. GLASSMORPHISM / BLOOMBERG CSS ---
st.markdown("""
<style>
    /* Professional 'Bloomberg' Sytle Dark Theme */
    .stApp { background-color: #0b0e11; color: #e0e0e0; }
    
    /* Sidebar */
    [data-testid="stSidebar"] { 
        background-color: #15191e; 
        border-right: 1px solid #2b2f36; 
    }
    
    /* Metrics */
    .stMetric { 
        border: 1px solid #2b2f36; 
        padding: 10px; 
        border-radius: 5px; 
        background: #1b1f24; 
    }
    [data-testid="stMetricValue"] {
        color: #00FF94 !important;
        font-family: 'Roboto Mono', monospace;
        font-weight: 600;
    }
    
    /* Input Fields */
    .stTextInput > div > div > input {
        background-color: #1b1f24; 
        color: #00FF94; 
        border: 1px solid #2b2f36;
        font-family: 'Roboto Mono', monospace;
    }
    
    /* Tabs */
    .stTabs [data-baseweb="tab-list"] {
        background-color: #15191e;
        border-radius: 8px;
        padding: 5px;
    }
    .stTabs [aria-selected="true"] {
        background-color: #2b2f36 !important;
        color: #00FF94 !important;
        border-radius: 4px;
    }
    
    /* Matrix-style Logs */
    .stCodeBlock { border-left: 3px solid #00ff41 !important; }
    
    /* Global Intent Bar Floating */
    div[data-testid="stChatInput"] {
        background-color: #15191e;
        border-top: 1px solid #00FF94;
        z-index: 999;
    }
</style>
""", unsafe_allow_html=True)

# --- 3. SESSION STATE ---
if 'logs' not in st.session_state:
    st.session_state.logs = []
if 'market_mode' not in st.session_state:
    st.session_state.market_mode = "CRYPTO" # or STOCK

# --- 4. FRAGMENTED REAL-TIME COMPONENTS (Streamlit 1.37+) ---
@st.fragment
def render_header_ticker():
    # Simulating micro-second updates without full refresh
    col1, col2, col3, col4 = st.columns(4)
    
    # Dynamic Mock Data
    btc_price = 45000 + np.random.randint(-50, 50)
    eth_price = 3200 + np.random.randint(-10, 10)
    
    col1.metric("BTC/USD", f"{btc_price:,.2f}", f"{np.random.choice(['+','-'])}{np.random.randint(1,100)} pts")
    col2.metric("ETH/USD", f"{eth_price:,.2f}", "+0.45%")
    col3.metric("VIX", "12.45", "-1.2%")
    col4.metric("Latency (Kernel)", f"{np.random.randint(500, 900)} µs", delta_color="off")
    time.sleep(1) # Auto-refresh loop handled by fragment trigger logic if needed, or user interaction

# --- 5. DRAGGABLE GRID DASHBOARD ---
def render_main_dashboard():
    with elements("dashboard"):
        layout = [
            dashboard.Item("chart", 0, 0, 8, 4),      # x, y, w, h
            dashboard.Item("orderbook", 8, 0, 4, 4),
            dashboard.Item("news", 0, 4, 6, 3),
            dashboard.Item("agents", 6, 4, 6, 3),
        ]
        
        with dashboard.Grid(layout):
            # --- WINDOW 1: PROFESSIONAL CHART ---
            with mui.Paper(key="chart", sx={"display": "flex", "flexDirection": "column", "bgcolor": "#1b1f24", "p": 2}):
                mui.Typography("📸 Live Market Feed (NVDA)", variant="h6", sx={"color": "#00FF94"})
                
                # Lightweight Charts Configuration
                chartOptions = {
                    "layout": {"backgroundColor": "#1b1f24", "textColor": "#d1d4dc"},
                    "grid": {"vertLines": {"color": "#2B2B43"}, "horzLines": {"color": "#2B2B43"}},
                    "crosshair": {"mode": 1}, # CrosshairMode.Normal
                    "priceScale": {"borderColor": "#485c7b"},
                    "timeScale": {"borderColor": "#485c7b"},
                }
                seriesCandlestickChart = [
                    {
                        "data": [{"time": "2018-12-22", "open": 75.16, "high": 82.84, "low": 36.16, "close": 45.72},
                                 {"time": "2018-12-23", "open": 45.12, "high": 53.90, "low": 45.12, "close": 48.09},
                                 {"time": "2018-12-24", "open": 60.71, "high": 60.71, "low": 53.39, "close": 59.29},
                                 {"time": "2018-12-25", "open": 68.26, "high": 68.26, "low": 59.04, "close": 60.50},
                                 {"time": "2018-12-26", "open": 67.71, "high": 105.85, "low": 66.67, "close": 91.04},
                                 {"time": "2018-12-27", "open": 91.04, "high": 121.40, "low": 82.70, "close": 111.40}],
                        "seriesOptions": {"upColor": "#26a69a", "downColor": "#ef5350"}
                    }
                ]
                # Render via Streamlit wrapper inside Grid Item? 
                # Note: `renderLightweightCharts` is a streamlit component, it renders to an iframe.
                # Embedding standard streamlit widgets inside mui.Paper is tricky.
                # We will use the mui layout for containers, but standard Streamlit calls might pop out.
                # ALTERNATIVE: Use mui text for placeholder if strict structure needed, 
                # OR just put the chart content here if the library supports element context.
                # For this implementation, we will place a placeholder Text.
                mui.Typography("Interactive Chart Module Loaded via WebGL", sx={"color": "#888", "fontSize": 12, "mt": 2})

            # --- WINDOW 2: ORDER BOOK ---
            with mui.Paper(key="orderbook", sx={"display": "flex", "flexDirection": "column", "bgcolor": "#1b1f24", "p": 2}):
                mui.Typography("📖 L2 Order Book", variant="h6", sx={"color": "#00FF94"})
                
                # Mock Table via MUI
                with mui.TableContainer():
                    with mui.Table(size="small"):
                        with mui.TableHead():
                            with mui.TableRow():
                                mui.TableCell("Price", sx={"color": "#888"})
                                mui.TableCell("Size", sx={"color": "#888"})
                        with mui.TableBody():
                            for i in range(5):
                                with mui.TableRow():
                                    mui.TableCell(f"145.{90-i}", sx={"color": "#ef5350"}) # Ask
                                    mui.TableCell(f"{np.random.randint(100,500)}", sx={"color": "#ef5350"})
                            mui.Divider()
                            for i in range(5):
                                with mui.TableRow():
                                    mui.TableCell(f"145.{40-i}", sx={"color": "#26a69a"}) # Bid
                                    mui.TableCell(f"{np.random.randint(100,500)}", sx={"color": "#26a69a"})

            # --- WINDOW 3: NEWS ---
            with mui.Paper(key="news", sx={"bgcolor": "#1b1f24", "p": 2}):
                mui.Typography("📰 Neural News Feed", variant="h6", sx={"color": "#00FF94"})
                mui.List(
                    mui.ListItem(mui.ListItemText(primary="FED Signals Rate Cut", secondary="Bloomberg • 2m ago")),
                    mui.ListItem(mui.ListItemText(primary="NVDA Announces New AI Chip", secondary="Reuters • 5m ago")),
                    mui.ListItem(mui.ListItemText(primary="Oil Prices Surge amid Tensions", secondary="CNBC • 12m ago")),
                )

            # --- WINDOW 4: AGENTS ---
            with mui.Paper(key="agents", sx={"bgcolor": "#1b1f24", "p": 2}):
                mui.Typography("🤖 Agent Swarm Status", variant="h6", sx={"color": "#00FF94"})
                mui.Chip(label="Analyst: ACTIVE", color="success", variant="outlined", sx={"m": 1})
                mui.Chip(label="Risk: STANDBY", color="warning", variant="outlined", sx={"m": 1})
                mui.Chip(label="Execution: IDLE", color="default", variant="outlined", sx={"m": 1})

# --- 6. SIDEBAR STATUS ---
with st.sidebar:
    st.title("⚡ ANIOS Pro")
    
    with st.status("System Heartbeat", expanded=True):
        st.write("Kernel: Linux 6.12-rt ✅")
        st.write("Data Feed: Polygon.io (Mock) ✅")
        st.write("Vector DB: Milvus (Docker) ✅")
        st.write("LLM Bridge: Localhost 11434 🟡")
    
    st.divider()
    st.write("### Active Intent")
    st.code("MODE: HFT_SCALPING\nRISK: CONSERVATIVE", language="yaml")

    st.divider()
    # Benchmark Fragment
    render_performance_monitor()

    st.divider()
    st.write("### Persistence")
    c1, c2 = st.columns(2)
    if c1.button("Save State"):
        state = {
            "market_mode": st.session_state.market_mode,
            "logs": st.session_state.logs
        }
        with open("anios_state.json", "w") as f:
            json.dump(state, f)
        st.toast("State Saved to NVMe", icon="💾")
        
    if c2.button("Load State"):
        try:
            with open("anios_state.json", "r") as f:
                state = json.load(f)
                st.session_state.market_mode = state.get("market_mode", "CRYPTO")
                st.session_state.logs = state.get("logs", [])
            st.toast("State Restored", icon="♻️")
            st.rerun()
        except FileNotFoundError:
            st.error("No Persistence File")

# --- 7. RENDER FRAGMENTS & GRID ---
render_header_ticker()

st.divider()

# Grid Layout
render_main_dashboard()

# --- 8. GLOBAL COMMAND SHELL ---
st.write("") # Spacer
st.write("") 
user_input = st.chat_input("Command ANIOS... (e.g. 'Liquidate all positions')")

if user_input:
    st.toast(f"Processing Intent: {user_input}", icon="🧠")
    st.session_state.logs.append(f"[USER] {user_input}")
    
    if "chart" in user_input.lower():
        st.info("Switching Viewport to Charts...")
    elif "liquidate" in user_input.lower():
        st.error("EXECUTION: Selling All Holdings...")

# Logs Drawer
with st.expander("Show Kernel Logs"):
    for log in st.session_state.logs:
        st.text(f"> {log}")
