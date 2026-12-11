
# ============================================================
# FILE 1: atlas_backend.py
# DESI∞ V6.2.0 — ATLAS CENTRAL BACKEND LAUNCHER
# ============================================================

import os
import sys
import logging
import importlib.util
from pathlib import Path

import uvicorn

ROOT = Path(__file__).resolve().parent
os.chdir(ROOT)

HOST = os.getenv("ATLAS_HOST", "127.0.0.1")
PORT = int(os.getenv("ATLAS_PORT", "8000"))

REQUIRED_FILES = [
    "desi_master_core.py",
    "api_server.py",
    "ai_evaluator.py",
]

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | ATLAS BACKEND | %(levelname)s | %(message)s"
)

logger = logging.getLogger("ATLAS_BACKEND")


def validate_project():
    logger.info("Checking DESI∞ project structure...")

    missing = []

    for filename in REQUIRED_FILES:
        path = ROOT / filename

        if path.exists():
            logger.info("FOUND: %s", filename)
        else:
            missing.append(filename)
            logger.error("MISSING: %s", filename)

    if missing:
        raise FileNotFoundError(
            "Required project files are missing: "
            + ", ".join(missing)
        )

    logger.info("Project structure validation passed.")


def validate_backend():
    logger.info("Checking backend application...")

    spec = importlib.util.find_spec("api_server")

    if spec is None:
        raise ImportError("Cannot locate api_server.py")

    from api_server import app

    if app is None:
        raise RuntimeError("api_server.py does not expose an app.")

    logger.info("Backend application loaded successfully.")
    return app


def start_backend():
    validate_project()
    validate_backend()

    logger.info("Starting ATLAS backend...")
    logger.info("Address: http://%s:%s", HOST, PORT)

    uvicorn.run(
        "api_server:app",
        host=HOST,
        port=PORT,
        reload=False,
        log_level="info"
    )


if __name__ == "__main__":
    try:
        start_backend()

    except KeyboardInterrupt:
        logger.info("ATLAS backend stopped by user.")

    except Exception:
        logger.exception("ATLAS backend startup failed.")
        sys.exit(1)


# ============================================================
# FILE 2: atlas_frontend.py
# DESI∞ V6.2.0 — ATLAS CENTRAL AI FRONTEND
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

st.markdown("""
<style>
.main {
    background-color: #080d18;
}
.stApp {
    background-color: #080d18;
    color: #e8f1ff;
}
h1, h2, h3 {
    color: #42a5ff;
}
.status {
    padding: 12px;
    border-radius: 8px;
    background: #111e32;
    margin-bottom: 10px;
}
</style>
""", unsafe_allow_html=True)


def backend_health():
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


def send_message(message):
    """
    Requires api_server.py to implement POST /api/chat.

    Expected request:
        {"message": "User question"}

    Expected response:
        {"response": "AI response"}
    """

    try:
        response = requests.post(
            f"{BACKEND_URL}/api/chat",
            json={"message": message},
            timeout=60
        )

        response.raise_for_status()
        data = response.json()

        return data.get(
            "response",
            data.get("message", "The backend returned no response.")
        )

    except requests.RequestException as error:
        return f"Backend communication error: {error}"


# ------------------------------------------------------------
# SIDEBAR
# ------------------------------------------------------------

with st.sidebar:
    st.title("🧠 ATLAS")
    st.caption("DESI∞ INFINITY SYSTEM | V6.2.0")

    st.divider()

    st.subheader("System Navigation")

    page = st.radio(
        "Select workspace",
        [
            "AI Assistant",
            "System Overview",
            "Research Workspace",
            "Knowledge Intelligence",
            "Safety and Monitoring",
            "System Information"
        ]
    )

    st.divider()

    online, health_data = backend_health()

    if online:
        st.success("Backend Connected")
    else:
        st.error("Backend Offline")

    st.caption("ATLAS Central Interface")


# ------------------------------------------------------------
# MAIN HEADER
# ------------------------------------------------------------

st.title("ATLAS")
st.subheader("Artificial Intelligence and Scientific Intelligence Platform")

st.caption(
    "DESI∞ V6.2.0 | Hybrid Intelligence Architecture"
)

st.divider()


# ------------------------------------------------------------
# AI ASSISTANT
# ------------------------------------------------------------

if page == "AI Assistant":

    st.header("ATLAS AI Assistant")

    st.write(
        "Central interface for communication with the "
        "ATLAS backend and connected intelligence modules."
    )

    if "chat_history" not in st.session_state:
        st.session_state.chat_history = []

    for item in st.session_state.chat_history:
        with st.chat_message(item["role"]):
            st.write(item["content"])

    user_message = st.chat_input(
        "Ask ATLAS a question..."
    )

    if user_message:

        st.session_state.chat_history.append({
            "role": "user",
            "content": user_message
        })

        with st.chat_message("user"):
            st.write(user_message)

        with st.chat_message("assistant"):
            with st.spinner("Communicating with ATLAS..."):
                answer = send_message(user_message)

            st.write(answer)

        st.session_state.chat_history.append({
            "role": "assistant",
            "content": answer
        })


# ------------------------------------------------------------
# SYSTEM OVERVIEW
# ------------------------------------------------------------

elif page == "System Overview":

    st.header("ATLAS System Overview")

    online, health_data = backend_health()

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            "Backend",
            "ONLINE" if online else "OFFLINE"
        )

    with col2:
        st.metric(
            "Architecture",
            "Hybrid"
        )

    with col3:
        st.metric(
            "System Version",
            "6.2.0"
        )

    st.subheader("Connected Infrastructure")

    components = [
        "DESI∞ Master Core",
        "ATLAS Intelligence Engine",
        "Knowledge Graph and RAG",
        "Multi-AI Gateway",
        "Multi-Agent Orchestration",
        "Medical Research Intelligence",
        "Biomedical Data Processing",
        "Safety and Ethics Engine",
        "Failure Detection and Recovery",
        "AI Evaluation Engine",
        "Docker Infrastructure",
        "Database Infrastructure"
    ]

    for component in components:
        st.write(f"• {component}")

    st.info(
        "These are planned integration components. "
        "Their actual operational status must be verified "
        "by their respective modules."
    )


# ------------------------------------------------------------
# RESEARCH WORKSPACE
# ------------------------------------------------------------

elif page == "Research Workspace":

    st.header("Scientific Research Workspace")

    st.write(
        "Central workspace for scientific research, "
        "biomedical studies and evidence analysis."
    )

    st.info(
        "Research tools must be connected to their "
        "implemented backend modules before use."
    )


# ------------------------------------------------------------
# KNOWLEDGE INTELLIGENCE
# ------------------------------------------------------------

elif page == "Knowledge Intelligence":

    st.header("Knowledge Intelligence")

    st.write(
        "Planned connection point for Neo4j, Qdrant, "
        "scientific knowledge repositories and Graph RAG."
    )

    st.info(
        "Knowledge retrieval will become operational "
        "when the corresponding services are configured."
    )


# ------------------------------------------------------------
# SAFETY AND MONITORING
# ------------------------------------------------------------

elif page == "Safety and Monitoring":

    st.header("Safety and System Monitoring")

    online, health_data = backend_health()

    if online:
        st.success("Backend health endpoint responded.")
        st.json(health_data)
    else:
        st.error("Backend health endpoint is unavailable.")
        st.write(health_data)

    st.warning(
        "This interface does not authorize clinical decisions, "
        "surgical actions or physical-device control."
    )


# ------------------------------------------------------------
# SYSTEM INFORMATION
# ------------------------------------------------------------

elif page == "System Information":

    st.header("ATLAS System Information")

    st.write("System: DESI∞ INFINITY SYSTEM")
    st.write("Version: 6.2.0")
    st.write("AI subsystem: ATLAS")
    st.write("Architecture: Hybrid")
    st.write("Frontend: Streamlit")
    st.write("Backend: FastAPI application through Uvicorn")
    st.write("Communication: HTTP API")

    st.write(
        "Interface timestamp:",
        datetime.now().astimezone().isoformat()
    )

    st.caption(
        "The interface is an integration shell, "
        "not proof that all proposed AI capabilities are implemented."
    )
