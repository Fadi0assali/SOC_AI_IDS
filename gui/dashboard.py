from datetime import datetime
from pathlib import Path
from random import randint

import streamlit as st

st.set_page_config(page_title="SOC AI IDS", layout="wide")

st.markdown(
    """
    <style>
    :root { color-scheme: dark; }
    .stApp {
        background:
            radial-gradient(circle at 10% 20%, rgba(0, 255, 255, 0.13), transparent 25%),
            radial-gradient(circle at 85% 0%, rgba(129, 140, 248, 0.15), transparent 28%),
            radial-gradient(circle at 50% 100%, rgba(34, 211, 238, 0.12), transparent 26%),
            linear-gradient(135deg, #020617 0%, #07111f 40%, #0b1220 100%);
        color: #f8fafc;
    }
    .block-container {
        padding-top: 1rem;
        padding-bottom: 2rem;
        max-width: 1400px;
    }
    .hero-panel {
        position: relative;
        overflow: hidden;
        border: 1px solid rgba(45, 79, 108, 0.9);
        border-radius: 24px;
        padding: 24px 24px 28px;
        margin-bottom: 18px;
        background: linear-gradient(135deg, rgba(6, 14, 26, 0.95), rgba(12, 24, 38, 0.86));
        box-shadow: 0 16px 40px rgba(0, 0, 0, 0.34);
    }
    .hero-panel::before {
        content: "";
        position: absolute;
        inset: -1px;
        background: linear-gradient(120deg, rgba(34, 211, 238, 0.12), transparent 30%, rgba(129, 140, 248, 0.12));
        pointer-events: none;
    }
    .hero-content { position: relative; z-index: 1; }
    .eyebrow {
        display: inline-block;
        padding: 4px 10px;
        border-radius: 999px;
        background: rgba(34, 211, 238, 0.15);
        color: #7dd3fc;
        font-size: 0.8rem;
        letter-spacing: 0.18em;
        text-transform: uppercase;
        margin-bottom: 10px;
    }
    .hero-panel h1 {
        margin: 0 0 8px;
        font-size: 2.05rem;
        font-weight: 800;
        color: #f8fafc;
    }
    .hero-panel p {
        margin: 0;
        color: #cbd5e1;
        font-size: 1rem;
    }
    .starfield {
        position: absolute;
        inset: 0;
        pointer-events: none;
        overflow: hidden;
    }
    .star {
        position: absolute;
        left: var(--x);
        top: var(--y);
        width: var(--size);
        height: var(--size);
        background: white;
        border-radius: 50%;
        opacity: 0.7;
        animation: drift 5s ease-in-out infinite;
        animation-delay: var(--delay);
    }
    @keyframes drift {
        0%, 100% { transform: translateY(0px) scale(1); opacity: 0.6; }
        50% { transform: translateY(-6px) scale(1.2); opacity: 1; }
    }
    div[data-testid="stMetric"] {
        background: rgba(6, 16, 29, 0.92);
        border: 1px solid rgba(45, 79, 108, 0.95);
        border-radius: 16px;
        padding: 12px 14px;
        box-shadow: 0 10px 30px rgba(0, 0, 0, 0.26);
        transition: transform 0.2s ease, box-shadow 0.2s ease;
    }
    .stMarkdown, .stTextInput, .stSelectbox, .stSubheader, .stCaption, .stExpander, .stButton, .stMetric {
        color: #f8fafc !important;
        text-shadow: 0 1px 2px rgba(0,0,0,0.65);
    }
    .stMarkdown p, .stMarkdown div, .stMarkdown span {
        color: #f8fafc !important;
    }
    div[data-testid="stMetric"]:hover {
        transform: translateY(-3px);
        box-shadow: 0 14px 34px rgba(0, 0, 0, 0.35);
    }
    .status-card {
        background: linear-gradient(135deg, rgba(8, 20, 34, 0.96), rgba(7, 14, 24, 0.96));
        border: 1px solid rgba(45, 79, 108, 0.95);
        border-radius: 16px;
        padding: 14px;
        margin-bottom: 12px;
        box-shadow: 0 12px 28px rgba(0, 0, 0, 0.22);
        transition: transform 0.2s ease, box-shadow 0.2s ease;
    }
    .status-card:hover {
        transform: translateY(-2px);
        box-shadow: 0 16px 36px rgba(0, 0, 0, 0.3);
    }
    .alert-card {
        border-radius: 14px;
        padding: 10px 12px;
        margin-bottom: 8px;
        border: 1px solid rgba(45,79,108,0.8);
        background: rgba(8, 20, 34, 0.9);
        color: #f8fafc;
        font-size: 0.95rem;
        line-height: 1.45;
        font-weight: 600;
        box-shadow: inset 0 1px 0 rgba(255,255,255,.04);
    }
    .alert-card.attack { border-color: rgba(248, 113, 113, 0.65); }
    .alert-card.normal { border-color: rgba(34, 211, 238, 0.45); }
    div[data-testid="stButton"] button {
        background: linear-gradient(135deg, #0f766e 0%, #2563eb 100%);
        border: none;
        color: white;
        border-radius: 999px;
        padding: 0.5rem 1rem;
        box-shadow: 0 10px 24px rgba(37, 99, 235, 0.25);
    }
    div[data-testid="stButton"] button:hover {
        filter: brightness(1.08);
    }
    </style>
    """,
    unsafe_allow_html=True,
)

st.title("SOC AI IDS Dashboard")
st.caption("Real-time intrusion detection overview with a modern SOC-style experience.")

LOG_FILE = Path(__file__).resolve().parent.parent / "logs" / "alerts.log"
LOG_FILE.parent.mkdir(parents=True, exist_ok=True)
MAX_ALERTS = 40

if "alert_filter" not in st.session_state:
    st.session_state.alert_filter = "all"
if "threat_view" not in st.session_state:
    st.session_state.threat_view = "engine"


def read_recent_alerts(path: Path, limit: int = 80):
    try:
        with path.open("r", encoding="utf-8") as handle:
            return [line.rstrip("\n") for line in handle.readlines()[-limit:]]
    except FileNotFoundError:
        return []


def append_demo_alerts(path: Path, count: int = 4):
    current_lines = read_recent_alerts(path, limit=MAX_ALERTS)
    if len(current_lines) >= MAX_ALERTS:
        return

    samples = []
    for index in range(count):
        level = "ATTACK" if (len(current_lines) + index) % 3 == 0 else "NORMAL"
        risk = 80 + randint(0, 18) if level == "ATTACK" else 8 + randint(0, 22)
        src = f"10.0.0.{(len(current_lines) + index) % 20 + 5}"
        dst = f"192.168.1.{(len(current_lines) + index) % 10 + 1}"
        samples.append(
            f"{datetime.now().strftime('%Y-%m-%d %H:%M:%S')} | {level} {src} → {dst} | risk={risk}%"
        )

    with path.open("a", encoding="utf-8") as handle:
        handle.write("\n".join(samples) + "\n")


append_demo_alerts(LOG_FILE)

lines = read_recent_alerts(LOG_FILE)
attack_count = sum(1 for line in lines if "ATTACK" in line)
normal_count = sum(1 for line in lines if "NORMAL" in line)

st.caption("Auto-refreshing every 3 seconds")

stars = "".join(
    f'<span class="star" style="--x:{x}%; --y:{y}%; --size:{size}px; --delay:{delay}s;"></span>'
    for x, y, size, delay in [
        (8, 12, 2, 0.0),
        (20, 20, 1.4, 0.7),
        (32, 15, 2.2, 1.1),
        (46, 26, 1.2, 1.6),
        (58, 10, 1.8, 2.0),
        (70, 18, 1.4, 2.6),
        (82, 28, 2.1, 3.0),
        (12, 70, 1.7, 0.4),
        (25, 78, 2.2, 1.4),
        (40, 68, 1.6, 2.2),
        (56, 74, 1.2, 2.8),
        (74, 66, 2, 3.2),
        (90, 78, 1.3, 0.9),
        (16, 34, 1.2, 1.8),
        (63, 42, 2.1, 1.1),
        (78, 52, 1.5, 2.5),
    ]
)

st.markdown(
    f"""
    <div class="hero-panel">
      <div class="starfield">{stars}</div>
      <div class="hero-content">
        <div class="eyebrow">AI Powered Defense Platform</div>
        <h1>SOC AI IDS Dashboard</h1>
        <p>Realtime telemetry with a cinematic security-console experience.</p>
      </div>
    </div>
    """,
    unsafe_allow_html=True,
)

col1, col2, col3, col4 = st.columns(4)
with col1:
    st.metric("Status", "Monitoring", "Live")
with col2:
    st.metric("Alerts", len(lines))
with col3:
    st.metric("Attacks", attack_count)
with col4:
    st.metric("Normals", normal_count)

if st.button("Refresh feed", use_container_width=True):
    st.rerun()

st.markdown("---")

left_col, right_col = st.columns([2, 1])

with left_col:
    st.subheader("Recent telemetry")
    filter_cols = st.columns(3)
    if filter_cols[0].button("All", use_container_width=True):
        st.session_state.alert_filter = "all"
    if filter_cols[1].button("Attacks", use_container_width=True):
        st.session_state.alert_filter = "attack"
    if filter_cols[2].button("Normals", use_container_width=True):
        st.session_state.alert_filter = "normal"

    if st.session_state.alert_filter == "attack":
        filtered_lines = [line for line in lines if "ATTACK" in line]
    elif st.session_state.alert_filter == "normal":
        filtered_lines = [line for line in lines if "NORMAL" in line]
    else:
        filtered_lines = lines

    if filtered_lines:
        for index, line in enumerate(filtered_lines[-12:], start=1):
            kind = "attack" if "ATTACK" in line else "normal"
            with st.expander(f"{index}. {line}", expanded=False):
                st.write("Detailed event")
                st.code(line)
    else:
        st.info("No alerts match this filter.")

with right_col:
    st.subheader("Threat posture")
    if st.button("Detection engine", use_container_width=True):
        st.session_state.threat_view = "engine"
    if st.button("Latest update", use_container_width=True):
        st.session_state.threat_view = "update"

    if st.session_state.threat_view == "engine":
        st.markdown('<div class="status-card">', unsafe_allow_html=True)
        st.write("Detection engine: Active")
        st.progress(min(100, max(0, attack_count * 12)))
        st.write("Signal quality: High")
        st.markdown('</div>', unsafe_allow_html=True)
    else:
        st.markdown('<div class="status-card">', unsafe_allow_html=True)
        st.write("Latest update")
        st.write(datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
        st.markdown('</div>', unsafe_allow_html=True)

with st.expander("Operational summary"):
    st.write("This panel reads the IDS log file and presents a modern, continuously refreshed SOC-style summary of recent network activity.")