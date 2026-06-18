import streamlit as st
import time

# إعداد واجهة النظام
st.set_page_config(page_title="Distributed Replication Engine", layout="wide")

# تهيئة السيرفرات في الذاكرة (Session State)
if 'cluster' not in st.session_state:
    st.session_state.cluster = {
        "Node-A": {"data": "INITIAL_STATE", "sync": True},
        "Node-B": {"data": "INITIAL_STATE", "sync": True},
        "Node-C": {"data": "INITIAL_STATE", "sync": True}
    }

st.title("🌐 Distributed Data Replication Engine")
st.markdown("محاكاة احترافية لعملية Data Replication لضمان تطابق البيانات (Consistency) عبر العناقيد.")

# واجهة التحكم الجانبية
st.sidebar.header("⚙️ Data Orchestrator")
input_val = st.sidebar.text_input("إدخال بيانات (Transaction):")

if st.sidebar.button("نشر وتزامن البيانات (Replicate)"):
    with st.spinner('جاري مزامنة البيانات عبر جميع العقد...'):
        # محاكاة زمن التأخير في الشبكة
        time.sleep(1) 
        for node in st.session_state.cluster:
            st.session_state.cluster[node]["data"] = input_val
            st.session_state.cluster[node]["sync"] = True
    st.sidebar.success("تم التزامن بنجاح عبر جميع العقد!")

# لوحة المراقبة المركزية
st.subheader("لوحة مراقبة العقد (Cluster Nodes Monitor)")
cols = st.columns(3)
for i, (name, info) in enumerate(st.session_state.cluster.items()):
    with cols[i]:
        color = "green" if info["sync"] else "red"
        st.metric(label=f"📡 {name}", value=info["data"])
        st.write(f"الحالة: :{color}[{ 'Synced' if info['sync'] else 'Out of Sync'}]")

st.markdown("---")

# توضيح مفاهيمي للمعيد
st.write("### 🧠 التحليل التقني المطبق:")
st.info("""
هذا النظام يطبق Synchronous Data Replication. 
- التزامن (Synchronization): يتم تحديث جميع الـ Replicas لضمان عدم وجود تضارب.
- التوافر (Availability): البيانات متاحة في العقد المتعددة.
- الاتساق (Consistency): ضمان أن جميع العقد تملك نفس النسخة.
""")
