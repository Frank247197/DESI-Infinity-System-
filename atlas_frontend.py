
# ============================================================
# atlas_frontend.py
# DESI∞ INFINITY SYSTEM V6.2.0
# ATLAS — CENTRAL AI FRONTEND
# ============================================================

import os
import requests
import streamlit as st
from datetime import datetime

BACKEND_URL = os.getenv(
    "ATLAS_BACKEND_URL",
    "http://127.0.0.1:8000"
)

st.set_page_config(
    page_title="ATLAS | DESI∞",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ------------------------------------------------------------
# VISUAL DESIGN
# ------------------------------------------------------------

st.markdown("""
<style>
.stApp {
    background: #080d18;
    color: #e8f1ff;
}

h1, h2, h3 {
    color: #42a5ff;
}

[data-testid="stSidebar"] {
    background: #101a2b;
}

div[data-testid="stMetric"] {
    background: #111e32;
    padding: 15px;
    border-radius: 10px;
}

.stChatMessage {
    background: #111e32;
    border-radius: 10px;
}

</style>
""", unsafe_allow_html=True)


# ------------------------------------------------------------
# BACKEND COMMUNICATION
# ------------------------------------------------------------

def check_backend():
    try:
        response = requests.get(
            f"{BACKEND_URL}/health",
            timeout=5
        )

        if response.ok:
            return True, response.json()

        return False, {"error": response.status_code}

    except requests.RequestException as error:
        return False, {"error": str(error)}


def communicate_with_atlas(message):
    try:
        response = requests.post(
            f"{BACKEND_URL}/api/chat",
            json={"message": message},
            timeout=60
        )

        response.raise_for_status()

        result = response.json()

        return result.get(
            "response",
            "ATLAS returned no response."
        )

    except requests.RequestException as error:
        return f"Communication error: {error}"


# ------------------------------------------------------------
# SIDEBAR NAVIGATION
# ------------------------------------------------------------

with st.sidebar:

    st.title("🧠 ATLAS")
    st.caption("DESI∞ INFINITY SYSTEM")

    st.divider()

    page = st.radio(
        "MAIN NAVIGATION",
        [
            "AI Assistant",
            "Dashboard",
            "Scientific Research",
            "Knowledge Intelligence",
            "Medical Research",
            "System Monitoring",
            "System Information"
        ]
    )

    st.divider()

    connected, backend_status = check_backend()

    if connected:
        st.success("BACKEND ONLINE")
    else:
        st.error("BACKEND OFFLINE")

    st.caption("VERSION 6.2.0")


# ------------------------------------------------------------
# HEADER
# ------------------------------------------------------------

st.title("ATLAS")
st.subheader("Artificial Intelligence and Scientific Intelligence")

st.caption(
    "Ultimate Convergence of AGI, Bio-Computing and Predictive Medicine"
)

st.divider()


# ------------------------------------------------------------
# 1. AI ASSISTANT
# ------------------------------------------------------------

if page == "AI Assistant":

    st.header("ATLAS AI Assistant")

    st.write(
        "Communicate with the central ATLAS intelligence system."
    )

    if "messages" not in st.session_state:
        st.session_state.messages = []

    for message in st.session_state.messages:

        with st.chat_message(message["role"]):
            st.write(message["content"])

    prompt = st.chat_input("Ask ATLAS anything...")

    if prompt:

        st.session_state.messages.append({
            "role": "user",
            "content": prompt
        })

        with st.chat_message("user"):
            st.write(prompt)

        with st.chat_message("assistant"):

            with st.spinner("ATLAS is processing..."):

                answer = communicate_with_atlas(prompt)

            st.write(answer)

        st.session_state.messages.append({
            "role": "assistant",
            "content": answer
        })


# ------------------------------------------------------------
# 2. DASHBOARD
# ------------------------------------------------------------

elif page == "Dashboard":

    st.header("ATLAS Central Dashboard")

    connected, status = check_backend()

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Backend",
        "ONLINE" if connected else "OFFLINE"
    )

    col2.metric(
        "System Version",
        "6.2.0"
    )

    col3.metric(
        "Architecture",
        "HYBRID"
    )

    st.subheader("Core System Components")

    modules = [
        "DESI∞ Master Core",
        "ATLAS Intelligence Engine",
        "Knowledge Graph and RAG",
        "Multi-AI Gateway",
        "Multi-Agent Orchestration",
        "Scientific Research Intelligence",
        "Biomedical Data Processing",
        "Safety and Ethics Engine",
        "Failure Detection and Recovery",
        "AI Evaluation Engine",
        "Docker Infrastructure",
        "Database Infrastructure"
    ]

    for module in modules:
        st.write(f"• {module}")

    st.info(
        "Module names shown here are architecture components. "
        "Their operational status must be checked independently."
    )


# ------------------------------------------------------------
# 3. SCIENTIFIC RESEARCH
# ------------------------------------------------------------

elif page == "Scientific Research":

    st.header("Scientific Research Intelligence")

    st.write(
        "Central workspace for scientific research and "
        "evidence analysis."
    )

    st.info(
        "Connect this workspace to the ATLAS research modules "
        "when their interfaces are implemented."
    )


# ------------------------------------------------------------
# 4. KNOWLEDGE INTELLIGENCE
# ------------------------------------------------------------

elif page == "Knowledge Intelligence":

    st.header("Knowledge Intelligence")

    st.write(
        "Connection point for scientific knowledge, "
        "Graph RAG, Neo4j and Qdrant."
    )

    st.info(
        "Knowledge retrieval becomes operational after "
        "the database and retrieval services are connected."
    )


# ------------------------------------------------------------
# 5. MEDICAL RESEARCH
# ------------------------------------------------------------

elif page == "Medical Research":

    st.header("Biomedical and Medical Research")

    st.write(
        "Research workspace for biology, genetics, "
        "biochemistry, neuroscience and biomedical engineering."
    )

    st.warning(
        "This workspace is for research and education. "
        "It does not provide clinical diagnosis or treatment."
    )


# ------------------------------------------------------------
# 6. SYSTEM MONITORING
# ------------------------------------------------------------

elif page == "System Monitoring":

    st.header("System Monitoring")

    connected, status = check_backend()

    if connected:
        st.success("Backend health endpoint responded.")
        st.json(status)
    else:
        st.error("Backend is unavailable.")
        st.write(status)

    if st.button("Refresh Backend Status"):
        st.rerun()


# ------------------------------------------------------------
# 7. SYSTEM INFORMATION
# ------------------------------------------------------------

elif page == "System Information":

    st.header("System Information")

    st.write("System: DESI∞ INFINITY SYSTEM")
    st.write("Version: 6.2.0")
    st.write("AI subsystem: ATLAS")
    st.write("Frontend: Streamlit")
    st.write("Backend: FastAPI")
    st.write("Communication: HTTP API")

    st.write(
        "Current time:",
        datetime.now().astimezone().isoformat()
    )

    st.caption(
        "ATLAS central user interface."
    )
