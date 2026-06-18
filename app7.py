import streamlit as st
import pandas as pd
import time

# Page configuration for a professional dashboard look
st.set_page_config(page_title="Distributed Operations Center", layout="wide")

# Initialize cluster state
if 'nodes' not in st.session_state:
    st.session_state.nodes = {
        "Node-1": {"status": "Alive", "pulse": 100},
        "Node-2": {"status": "Alive", "pulse": 80},
        "Node-3": {"status": "Dead", "pulse": 0}
    }
    st.session_state.logs = ["System Online - Monitoring started..."]

# Dashboard Title
st.title("💓 Distributed System Operations Center (DSOC)")

# 1. KPI Dashboard
alive_count = len([n for n in st.session_state.nodes if st.session_state.nodes[n]["status"] == "Alive"])
kpi1, kpi2 = st.columns(2)
kpi1.metric("Active Nodes", alive_count)
kpi2.metric("Cluster Health", f"{(alive_count/3)*100:.0f}%")

# 2. Automated Heartbeat Decay Logic
for node in st.session_state.nodes:
    if st.session_state.nodes[node]["status"] == "Alive":
        st.session_state.nodes[node]["pulse"] -= 10
        if st.session_state.nodes[node]["pulse"] <= 0:
            st.session_state.nodes[node]["status"] = "Dead"
            st.session_state.nodes[node]["pulse"] = 0
            st.session_state.logs.append(f"CRITICAL: {node} connection timed out!")

# 3. Interactive Node Controls
cols = st.columns(3)
for i, (name, info) in enumerate(st.session_state.nodes.items()):
    with cols[i]:
        # Dynamic Heart Icon: 💓 for Alive, 💔 for Dead
        status_icon = "💓" if info["status"] == "Alive" else "💔"
        st.subheader(f"{status_icon} {name}")
        st.progress(info["pulse"] / 100)
        st.write(f"Pulse Level: {info['pulse']}")
        if st.button(f"Recover {name}", key=name):
            st.session_state.nodes[name] = {"status": "Alive", "pulse": 100}
            st.session_state.logs.append(f"SUCCESS: {name} recovered by Admin.")
            st.rerun()

# 4. Logs and Visualizations
c1, c2 = st.columns([1, 1])
with c1:
    st.write("### 📜 Live System Logs")
    for log in reversed(st.session_state.logs[-5:]):
        st.text(f"▷ {log}")

with c2:
    st.write("### 📊 Cluster Pulse History")
    chart_data = pd.DataFrame({n: [st.session_state.nodes[n]["pulse"]] for n in st.session_state.nodes})
    st.bar_chart(chart_data)

# Auto-refresh for "Live" monitoring effect
time.sleep(1)
st.rerun()
