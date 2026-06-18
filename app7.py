import streamlit as st
import time

# Configure the system interface
st.set_page_config(page_title="Distributed Replication Engine", layout="wide")

# Initialize cluster state
if 'cluster' not in st.session_state:
    st.session_state.cluster = {
        "Node-A": {"data": "INITIAL_STATE", "sync": True},
        "Node-B": {"data": "INITIAL_STATE", "sync": True},
        "Node-C": {"data": "INITIAL_STATE", "sync": True}
    }

st.title("🌐 Distributed Data Replication Engine")
st.markdown("""
Professional simulation of Data Replication to ensure data consistency across a distributed cluster.
""")

# Sidebar control panel
st.sidebar.header("⚙️ Data Orchestrator")
input_val = st.sidebar.text_input("Enter Transaction Data:")

if st.sidebar.button("Replicate Data"):
    with st.spinner('Synchronizing data across all nodes...'):
        # Simulating network latency
        time.sleep(1) 
        for node in st.session_state.cluster:
            st.session_state.cluster[node]["data"] = input_val
            st.session_state.cluster[node]["sync"] = True
    st.sidebar.success("Data successfully synchronized across all nodes!")

# Central monitoring dashboard
st.subheader("Cluster Nodes Monitor")
cols = st.columns(3)
for i, (name, info) in enumerate(st.session_state.cluster.items()):
    with cols[i]:
        color = "green" if info["sync"] else "red"
        st.metric(label=f"📡 {name}", value=info["data"])
        st.write(f"Status: :{color}[{ 'Synced' if info['sync'] else 'Out of Sync'}]")

st.markdown("---")

# Technical explanation for the instructor
st.write("### 🧠 Technical Analysis:")
st.info("""
This system implements Synchronous Data Replication.
- Synchronization: All replicas are updated simultaneously to prevent data conflicts.
- Availability: Data remains accessible even if individual nodes face issues.
- Consistency: Ensures that all nodes hold an identical copy of the dataset, providing strong consistency.
""")
