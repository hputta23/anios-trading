import time
import streamlit as st
import numpy as np

def measure_kernel_heartbeat():
    """
    Measures CPU Jitter (Kernel Latency).
    In a perfect Real-Time OS, a 1ms sleep should be close to 1,000,000 ns.
    """
    # Warmup
    time.sleep(0.001)
    
    start_time = time.perf_counter_ns()
    time.sleep(0.001) # 1ms sleep assumption
    end_time = time.perf_counter_ns()
    
    # Calculate Jitter
    # Expected: 1,000,000 ns
    # Actual: (end - start)
    duration_ns = end_time - start_time
    jitter_ns = abs(duration_ns - 1_000_000)
    
    return jitter_ns / 1_000 # Return in microseconds

@st.fragment(run_every="1s")
def render_performance_monitor():
    """
    Fragment that updates every second to test partial reruns.
    """
    start = time.perf_counter()
    
    # Run Benchmark
    jitter = measure_kernel_heartbeat()
    
    # Calculate Render Duration of this logic
    render_duration_ms = (time.perf_counter() - start) * 1000
    
    # Display in Sidebar or localized container
    st.markdown("### ⚡ Kernel Benchmarks")
    c1, c2 = st.columns(2)
    c1.metric("OS Jitter", f"{jitter:.2f} μs", delta="Target: <500μs", delta_color="inverse")
    c2.metric("Render Time", f"{render_duration_ms:.2f} ms", delta="Target: <50ms", delta_color="inverse")
    
    if jitter > 500:
        st.warning("High Jitter Detected! Recommend `chrt -r 99`")
    else:
        st.success("Real-Time Compliant")
