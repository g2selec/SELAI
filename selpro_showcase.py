"""
SELPRO AI Control Engineer — Dataset & Pipeline Showcase
=========================================================
Run with:  streamlit run selpro_showcase.py
"""

import streamlit as st
import json
import re
import random
import time
from pathlib import Path
from collections import defaultdict

# ── Page config ───────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="SELPRO AI — Dataset Showcase",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ── Theme & CSS ───────────────────────────────────────────────────────────────
st.markdown(
    """
<style>
@import url('https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@300;400;600;700&family=Inter:wght@300;400;600;700;800&display=swap');

/* ── Root palette ── */
:root {
    --bg:       #0a0e17;
    --surface:  #111827;
    --border:   #1e2d40;
    --accent:   #00d4ff;
    --accent2:  #7c3aed;
    --accent3:  #f59e0b;
    --green:    #10b981;
    --red:      #ef4444;
    --text:     #e2e8f0;
    --muted:    #64748b;
    --mono:     'JetBrains Mono', monospace;
    --sans:     'Inter', sans-serif;
}

/* ── Reset ── */
html, body, [class*="css"] {
    background-color: var(--bg) !important;
    color: var(--text) !important;
    font-family: var(--sans) !important;
}

.stApp { background-color: var(--bg) !important; }

/* ── Sidebar ── */
section[data-testid="stSidebar"] {
    background: var(--surface) !important;
    border-right: 1px solid var(--border) !important;
}

/* ── Headers ── */
h1, h2, h3, h4 { font-family: var(--sans) !important; font-weight: 800 !important; }

/* ── Metric cards ── */
.metric-card {
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: 12px;
    padding: 20px 24px;
    text-align: center;
    position: relative;
    overflow: hidden;
}
.metric-card::before {
    content: '';
    position: absolute;
    top: 0; left: 0; right: 0;
    height: 3px;
    background: linear-gradient(90deg, var(--accent), var(--accent2));
}
.metric-value {
    font-size: 2.4rem;
    font-weight: 800;
    font-family: var(--mono) !important;
    color: var(--accent);
    line-height: 1;
}
.metric-label {
    font-size: 0.72rem;
    color: var(--muted);
    letter-spacing: 0.12em;
    text-transform: uppercase;
    margin-top: 6px;
}

/* ── Pipeline step ── */
.pipeline-step {
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: 10px;
    padding: 18px 20px;
    margin-bottom: 12px;
    display: flex;
    align-items: flex-start;
    gap: 16px;
    transition: border-color 0.2s;
}
.pipeline-step:hover { border-color: var(--accent); }
.step-num {
    font-family: var(--mono) !important;
    font-size: 0.75rem;
    color: var(--accent);
    background: rgba(0,212,255,0.08);
    border: 1px solid rgba(0,212,255,0.25);
    border-radius: 6px;
    padding: 4px 9px;
    white-space: nowrap;
    margin-top: 2px;
}
.step-title {
    font-weight: 700;
    font-size: 0.95rem;
    color: var(--text);
    margin-bottom: 4px;
}
.step-desc {
    font-size: 0.82rem;
    color: var(--muted);
    line-height: 1.5;
}

/* ── Category badge ── */
.cat-badge {
    display: inline-block;
    padding: 3px 10px;
    border-radius: 20px;
    font-size: 0.72rem;
    font-weight: 600;
    letter-spacing: 0.06em;
    text-transform: uppercase;
    margin-right: 6px;
}

/* ── DSL block ── */
.dsl-block {
    background: #0d1117;
    border: 1px solid var(--border);
    border-left: 3px solid var(--accent);
    border-radius: 8px;
    padding: 16px 20px;
    font-family: var(--mono) !important;
    font-size: 0.82rem;
    line-height: 1.7;
    overflow-x: auto;
    color: #cdd6f4;
}
.dsl-kw    { color: #89b4fa; font-weight: 600; }
.dsl-block-name { color: #a6e3a1; }
.dsl-var   { color: #f5c2e7; }
.dsl-comment { color: #6c7086; font-style: italic; }
.dsl-string { color: #f9e2af; }
.dsl-num   { color: #fab387; }

/* ── Prompt box ── */
.prompt-box {
    background: rgba(124,58,237,0.08);
    border: 1px solid rgba(124,58,237,0.3);
    border-radius: 8px;
    padding: 14px 16px;
    font-size: 0.88rem;
    line-height: 1.6;
    color: #c4b5fd;
    margin-bottom: 12px;
}

/* ── Section header ── */
.section-eyebrow {
    font-family: var(--mono) !important;
    font-size: 0.68rem;
    letter-spacing: 0.18em;
    text-transform: uppercase;
    color: var(--accent);
    margin-bottom: 4px;
}
.section-title {
    font-size: 1.6rem;
    font-weight: 800;
    color: var(--text);
    margin-bottom: 6px;
    line-height: 1.2;
}
.section-sub {
    font-size: 0.88rem;
    color: var(--muted);
    margin-bottom: 24px;
    line-height: 1.5;
}

/* ── Stat bar ── */
.stat-bar-wrap {
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: 10px;
    padding: 14px 18px;
    margin-bottom: 10px;
}
.stat-bar-label {
    display: flex;
    justify-content: space-between;
    font-size: 0.82rem;
    margin-bottom: 8px;
    color: var(--text);
}
.stat-bar-track {
    background: #1e2d40;
    border-radius: 4px;
    height: 6px;
    overflow: hidden;
}
.stat-bar-fill {
    height: 100%;
    border-radius: 4px;
    transition: width 1s ease;
}

/* ── Tag pill ── */
.tag-pill {
    display: inline-block;
    padding: 2px 8px;
    border-radius: 4px;
    font-size: 0.7rem;
    font-family: var(--mono) !important;
    font-weight: 600;
    margin: 2px;
}

/* ── Gold example card ── */
.gold-card {
    background: linear-gradient(135deg, #0d1117 0%, #1a1030 100%);
    border: 1px solid rgba(245,158,11,0.3);
    border-left: 3px solid var(--accent3);
    border-radius: 10px;
    padding: 18px 20px;
    margin-bottom: 14px;
}
.gold-card-header {
    display: flex;
    align-items: center;
    gap: 10px;
    margin-bottom: 12px;
}
.gold-label {
    font-size: 0.68rem;
    font-family: var(--mono) !important;
    color: var(--accent3);
    letter-spacing: 0.12em;
    text-transform: uppercase;
    background: rgba(245,158,11,0.1);
    border: 1px solid rgba(245,158,11,0.2);
    padding: 2px 8px;
    border-radius: 4px;
}

/* ── Divider ── */
.fancy-divider {
    display: flex;
    align-items: center;
    gap: 12px;
    margin: 28px 0;
}
.fancy-divider-line {
    flex: 1;
    height: 1px;
    background: linear-gradient(90deg, transparent, var(--border), transparent);
}
.fancy-divider-dot {
    width: 6px; height: 6px;
    background: var(--accent);
    border-radius: 50%;
    box-shadow: 0 0 8px var(--accent);
}

/* ── Sidebar nav ── */
div[data-testid="stSelectbox"] label {
    color: var(--muted) !important;
    font-size: 0.72rem !important;
    letter-spacing: 0.1em !important;
    text-transform: uppercase !important;
}

/* ── Hide streamlit chrome ── */
#MainMenu, footer, header { visibility: hidden; }
.viewerBadge_container__1QSob { display: none; }
</style>
""",
    unsafe_allow_html=True,
)


# ── Data loading ──────────────────────────────────────────────────────────────
@st.cache_data
def load_data():
    data = {"train": [], "gold": [], "eval": []}
    for key, fname in [
        ("train", "train.jsonl"),
        ("gold", "gold_examples.jsonl"),
        ("eval", "eval.jsonl"),
    ]:
        p = Path(fname)
        if p.exists():
            with open(p) as f:
                data[key] = [json.loads(l) for l in f if l.strip()]
    return data


def categorize(sample):
    q = sample["messages"][1]["content"]
    a = sample["messages"][2]["content"]
    if "CANVAS_CONTEXT_INJECTED" in q:
        return "Modify Mode"
    if "<DSL>" not in a:
        if "?" in a:
            return "Clarifying"
        return "Conversational"
    if "AIN" in a:
        return "Analog Input"
    if "UP_CNT" in a or "DN_CNT" in a:
        return "Counter"
    if "T_PULSE" in a:
        return "Pulse Timer"
    if "TOFF" in a:
        return "TOFF Timer"
    if "TON" in a:
        return "TON Timer"
    if "SR(" in a or "RS(" in a:
        return "SR/RS Latch"
    if "IF " in a and "THEN" in a:
        return "Boolean / IF"
    if "SCALE" in a:
        return "Scale / Arith"
    if "EJECTOR" in a or ":= TRUE" in a:
        return "Set/Reset Coil"
    return "Other DSL"


CAT_COLORS = {
    "TON Timer": "#00d4ff",
    "TOFF Timer": "#06b6d4",
    "Pulse Timer": "#0ea5e9",
    "Counter": "#a78bfa",
    "Analog Input": "#10b981",
    "SR/RS Latch": "#f59e0b",
    "Set/Reset Coil": "#fb923c",
    "Boolean / IF": "#ec4899",
    "Modify Mode": "#ef4444",
    "Conversational": "#64748b",
    "Clarifying": "#94a3b8",
    "Scale / Arith": "#6366f1",
    "Other DSL": "#475569",
}


def highlight_dsl(code):
    kws = [
        "MODULE",
        "VAR",
        "END_VAR",
        "NETWORK",
        "END_NETWORK",
        "IF",
        "THEN",
        "ELSIF",
        "ELSE",
        "END_IF",
        "TRUE",
        "FALSE",
        "AND",
        "OR",
        "NOT",
    ]
    fbs = [
        "TON",
        "TOFF",
        "T_PULSE",
        "UP_CNT",
        "DN_CNT",
        "SR",
        "RS",
        "AIN",
        "PIDT",
        "GT",
        "LT",
        "GE",
        "LE",
        "EQ",
        "NE",
        "ADD",
        "SUBTRACT",
        "MULTIPLY",
        "SCALE",
    ]
    result = []
    for line in code.split("\n"):
        # Escape HTML special chars FIRST before any other processing
        line = line.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")

        if line.strip().startswith("(*"):
            escaped = line.replace(" ", "&nbsp;")
            result.append(f'<span class="dsl-comment">{escaped}</span>')
            continue

        # Preserve leading whitespace
        stripped = line.lstrip()
        indent = len(line) - len(stripped)
        indent_html = "&nbsp;" * indent

        for fb in fbs:
            stripped = re.sub(
                rf"\b({fb})\b", r'<span class="dsl-block-name">\1</span>', stripped
            )
        for kw in kws:
            stripped = re.sub(
                rf"\b({kw})\b", r'<span class="dsl-kw">\1</span>', stripped
            )
        stripped = re.sub(r"(T#\S+)", r'<span class="dsl-num">\1</span>', stripped)
        result.append(indent_html + stripped)
    return "<br>".join(result)


def cat_badge(cat):
    color = CAT_COLORS.get(cat, "#64748b")
    return f'<span class="cat-badge" style="background:{color}22;color:{color};border:1px solid {color}44">{cat}</span>'


def extract_dsl(text):
    m = re.search(r"<DSL>([\s\S]*?)</DSL>", text)
    if not m:
        return ""
    inner = m.group(1)
    # Dedent — find minimum indentation of non-empty lines
    lines = inner.split("\n")
    non_empty = [l for l in lines if l.strip()]
    if not non_empty:
        return "<DSL></DSL>"
    min_indent = min(len(l) - len(l.lstrip()) for l in non_empty)
    dedented = "\n".join(l[min_indent:] if len(l) >= min_indent else l for l in lines)
    return f"<DSL>{dedented}</DSL>"


def divider():
    st.markdown(
        '<div class="fancy-divider"><div class="fancy-divider-line"></div>'
        '<div class="fancy-divider-dot"></div>'
        '<div class="fancy-divider-line"></div></div>',
        unsafe_allow_html=True,
    )


# ── Sidebar ───────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown(
        """
    <div style="text-align:center;padding:20px 0 10px">
        <div style="font-size:2.2rem;margin-bottom:6px">⚡</div>
        <div style="font-size:1.1rem;font-weight:800;color:#e2e8f0">SELPRO AI</div>
        <div style="font-size:0.72rem;color:#64748b;letter-spacing:0.12em;text-transform:uppercase">
            AI Control Engineer
        </div>
    </div>
    """,
        unsafe_allow_html=True,
    )

    st.markdown("---")

    page = st.selectbox(
        "NAVIGATE",
        [
            "🏠  Overview",
            "🔄  Pipeline",
            "📦  Dataset Explorer",
            "🌟  Gold Examples",
            "🧠  Model Architecture",
            "📊  Training Results",
        ],
    )

    st.markdown("---")
    st.markdown(
        '<div style="font-size:0.72rem;color:#475569;text-align:center;'
        'letter-spacing:0.08em">SELEC CONTROLS PVT. LTD.<br>'
        "R&D — AI Automation</div>",
        unsafe_allow_html=True,
    )


# ── Load data ─────────────────────────────────────────────────────────────────
data = load_data()
train = data["train"]
gold = data["gold"]
evl = data["eval"]

cat_counts = defaultdict(int)
for s in train:
    cat_counts[categorize(s)] += 1

has_data = len(train) > 0


# ══════════════════════════════════════════════════════════════════════════════
#  PAGE 1 — OVERVIEW
# ══════════════════════════════════════════════════════════════════════════════
if page == "🏠  Overview":

    st.markdown(
        """
    <div style="padding: 32px 0 8px">
        <div class="section-eyebrow">SELEC CONTROLS — R&D AI INITIATIVE</div>
        <div class="section-title">Building a PLC AI from Scratch</div>
        <div class="section-sub">
            How do you teach a language model to speak ladder logic?<br>
            When real training data doesn't exist, you build it — systematically, 
            verifiably, and at scale.
        </div>
    </div>
    """,
        unsafe_allow_html=True,
    )

    # Metrics row
    total_samples = len(train) + len(gold) + len(evl)
    dsl_count = sum(1 for s in train if "<DSL>" in s["messages"][2]["content"])
    unique_cats = len(cat_counts)

    c1, c2, c3, c4, c5 = st.columns(5)
    metrics = [
        (c1, str(len(train)), "Training Samples"),
        (c2, str(len(gold)), "Gold Examples"),
        (c3, str(len(evl)), "Eval Samples"),
        (c4, str(unique_cats), "Logic Categories"),
        (c5, "3B", "Model Parameters"),
    ]
    for col, val, label in metrics:
        with col:
            st.markdown(
                f"""
            <div class="metric-card">
                <div class="metric-value">{val}</div>
                <div class="metric-label">{label}</div>
            </div>""",
                unsafe_allow_html=True,
            )

    divider()

    # The challenge
    col_a, col_b = st.columns([1.1, 1])
    with col_a:
        st.markdown(
            """
        <div class="section-eyebrow">THE CHALLENGE</div>
        <div style="font-size:1.25rem;font-weight:700;color:#e2e8f0;margin-bottom:12px">
            Zero real-world data. Custom DSL.<br>Fine-tuning from scratch.
        </div>
        <div style="font-size:0.88rem;color:#94a3b8;line-height:1.8">
            SELPRO+ uses a proprietary ladder logic DSL — a programming language 
            that no public AI model has ever seen. No Stack Overflow answers, 
            no GitHub repos, no pre-existing datasets.<br><br>
            Every training example had to be designed by hand — understanding what 
            patterns industrial engineers actually need, encoding the DSL grammar 
            rules, and generating thousands of verified correct examples before a 
            single model weight was updated.
        </div>
        """,
            unsafe_allow_html=True,
        )

    with col_b:
        st.markdown(
            '<div class="section-eyebrow">WHAT THE MODEL LEARNS</div>',
            unsafe_allow_html=True,
        )
        capabilities = [
            ("⏱", "Timer Logic", "TON, TOFF, T_PULSE with variable references"),
            ("🔢", "Counter Logic", "UP_CNT, DN_CNT with INIT annotations"),
            ("📡", "Analog Input", "AIN with PV scaling and comparator chaining"),
            ("🔒", "Latches", "SR/RS function blocks and set/reset coils"),
            ("✏️", "Modify Mode", "Read canvas context, modify only what's asked"),
            ("💬", "Conversation", "Ask ONE question when info is missing"),
        ]
        for icon, title, desc in capabilities:
            st.markdown(
                f"""
            <div class="pipeline-step">
                <div style="font-size:1.3rem">{icon}</div>
                <div>
                    <div class="step-title">{title}</div>
                    <div class="step-desc">{desc}</div>
                </div>
            </div>""",
                unsafe_allow_html=True,
            )

    divider()

    # Category distribution
    st.markdown(
        '<div class="section-eyebrow">DATASET COMPOSITION</div>', unsafe_allow_html=True
    )
    st.markdown(
        '<div style="font-size:1.1rem;font-weight:700;color:#e2e8f0;margin-bottom:16px">'
        "Training Sample Distribution</div>",
        unsafe_allow_html=True,
    )

    total = sum(cat_counts.values()) or 1
    sorted_cats = sorted(cat_counts.items(), key=lambda x: -x[1])

    for cat, count in sorted_cats:
        pct = count / total * 100
        color = CAT_COLORS.get(cat, "#64748b")
        st.markdown(
            f"""
        <div class="stat-bar-wrap">
            <div class="stat-bar-label">
                <span>{cat}</span>
                <span style="font-family:var(--mono);color:{color}">{count} &nbsp; {pct:.1f}%</span>
            </div>
            <div class="stat-bar-track">
                <div class="stat-bar-fill" style="width:{pct}%;background:{color}"></div>
            </div>
        </div>""",
            unsafe_allow_html=True,
        )


# ══════════════════════════════════════════════════════════════════════════════
#  PAGE 2 — PIPELINE
# ══════════════════════════════════════════════════════════════════════════════
elif page == "🔄  Pipeline":

    st.markdown(
        """
    <div style="padding:32px 0 8px">
        <div class="section-eyebrow">END-TO-END PROCESS</div>
        <div class="section-title">From Prompt to Canvas</div>
        <div class="section-sub">
            Seven stages — from understanding what engineers need, to a trained model
            that generates verified ladder logic and applies it directly to the SELPRO+ canvas.
        </div>
    </div>
    """,
        unsafe_allow_html=True,
    )

    steps = [
        (
            "01",
            "DSL Grammar Analysis",
            "Study the SELPRO+ DSL specification — every block type, pin signature, annotation format, "
            "and structural constraint. The model must generate code that compiles through the ANTLR parser "
            "without errors.",
            ["ANTLR4 grammar", "Pin signatures", "Annotation rules"],
        ),
        (
            "02",
            "Generator Design",
            "Write Python generators — one per logic category. Each generator randomly samples signal names, "
            "values, and structures from curated pools, then produces a verified (prompt, DSL) pair. "
            "Zero failures allowed before a sample enters the dataset.",
            ["36 generators", "Seeded randomness", "DSL validation"],
        ),
        (
            "03",
            "Synthetic Dataset Generation",
            "Run all generators to produce 3000 training samples, 500 eval samples, and 56 handcrafted "
            "gold examples. Every DSL response is wrapped in triple backticks so markdown rendering "
            "preserves annotation characters.",
            ["3056 train", "500 eval", "56 gold"],
        ),
        (
            "04",
            "Gold Example Curation",
            "Hand-write the most important examples: modify mode flows, edge cases, "
            "and failure patterns collected from real usage testing. These are added to train only — "
            "eval stays clean for honest loss measurement.",
            ["7 modify mode", "3 set/reset coil", "Manual review"],
        ),
        (
            "05",
            "Fine-Tuning (Kaggle GPU)",
            "Fine-tune Qwen2.5-Coder-3B using Unsloth LoRA on the merged dataset. "
            "3 epochs, rank-16 LoRA, ChatML template matched exactly to the Modelfile template. "
            "Final eval loss: 0.1094.",
            ["Unsloth LoRA r=16", "3 epochs", "loss 0.1094"],
        ),
        (
            "06",
            "Model Export & Deployment",
            "Export to GGUF Q4_K_M format and load into Ollama. The Modelfile system prompt "
            "matches the training SYSTEM_PROMPT exactly — mismatch causes the model to revert "
            "to base behavior. Temperature 0.1 for deterministic output.",
            ["GGUF Q4_K_M", "Ollama runtime", "Temp=0.1"],
        ),
        (
            "07",
            "SELPRO+ Integration",
            "WebView2 JavaScript intercepts the chat send event, injects canvas DSL context, "
            "and routes the AI response back to LadderToDslService → DslToLadderService → "
            "canvas elements. The entire round-trip is bidirectional.",
            ["WebView2 bridge", "C# services", "In-place canvas modify"],
        ),
    ]

    for num, title, desc, tags in steps:
        tag_html = " ".join(
            f'<span class="tag-pill" style="background:#00d4ff11;color:#00d4ff;'
            f'border:1px solid #00d4ff33">{t}</span>'
            for t in tags
        )
        st.markdown(
            f"""
        <div class="pipeline-step">
            <div class="step-num">{num}</div>
            <div style="flex:1">
                <div class="step-title">{title}</div>
                <div class="step-desc" style="margin-bottom:8px">{desc}</div>
                <div>{tag_html}</div>
            </div>
        </div>""",
            unsafe_allow_html=True,
        )

    divider()

    arch_lines = [
        "USER PROMPT  ─────────────────────────────────────────────────────────────",
        "&nbsp;&nbsp;&nbsp;&nbsp;│",
        "&nbsp;&nbsp;&nbsp;&nbsp;▼ (JS intercept — Enter key / Send button)",
        "needsCanvasContext()  ──→  REQUEST_CANVAS_DSL  ──→  C# LadderToDslService",
        "&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;│",
        "&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;▼",
        "&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;ConvertDiagramToDsl()",
        "&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[VAR block + INIT comments",
        "&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;+ NETWORK statements]",
        "&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;│",
        "&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;__selpro_receiveDsl()",
        "&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;│",
        "&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;▼",
        "INJECT CONTEXT  ──────────────────────────────────────────────────────────",
        "&nbsp;&nbsp;&nbsp;&nbsp;[CANVAS_CONTEXT_INJECTED]",
        "&nbsp;&nbsp;&nbsp;&nbsp;[Current canvas logic:]",
        "&nbsp;&nbsp;&nbsp;&nbsp;// INIT: pt_timer = T#5s",
        "&nbsp;&nbsp;&nbsp;&nbsp;&lt;DSL&gt; ... &lt;/DSL&gt;",
        "&nbsp;&nbsp;&nbsp;&nbsp;[User request:] {original prompt}",
        "&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;│",
        "&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;▼",
        "&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Ollama / selai model",
        "&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Qwen2.5-Coder-3B Q4_K_M",
        "&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;│",
        "&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;▼",
        "AI RESPONSE  ─────────────────────────────────────────────────────────────",
        "&nbsp;&nbsp;&nbsp;&nbsp;```",
        "&nbsp;&nbsp;&nbsp;&nbsp;&lt;DSL&gt;",
        "&nbsp;&nbsp;&nbsp;&nbsp;MODULE CurrentLogic;",
        "&nbsp;&nbsp;&nbsp;&nbsp;(* INIT:&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;pt_timer = T#10s *)",
        "&nbsp;&nbsp;&nbsp;&nbsp;...",
        "&nbsp;&nbsp;&nbsp;&nbsp;&lt;/DSL&gt;",
        "&nbsp;&nbsp;&nbsp;&nbsp;```",
        "&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;│",
        "&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;▼ (⚡ Send to SELPRO button)",
        "&nbsp;&nbsp;&nbsp;&nbsp;INSERT_DSL / MODIFY_DSL  ──→  C# ModifyExistingLogic()",
        "&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;│",
        "&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;▼",
        "&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;DslToLadderService",
        "&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;ConvertDslToDiagram()",
        "&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;│",
        "&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;▼",
        "&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;┌─────────────────────────────┐",
        "&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;│&nbsp;&nbsp;&nbsp;&nbsp;SELPRO+ CANVAS&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;│",
        "&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;│&nbsp;&nbsp;&nbsp;&nbsp;[TON0 block]&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;│",
        "&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;│&nbsp;&nbsp;&nbsp;&nbsp;[START contact]&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;│",
        "&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;│&nbsp;&nbsp;&nbsp;&nbsp;[fan coil]&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;│",
        "&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;└─────────────────────────────┘",
    ]
    st.markdown(
        f'<div class="dsl-block" style="border-left-color:#7c3aed">'
        + "<br>".join(arch_lines)
        + "</div>",
        unsafe_allow_html=True,
    )


# ══════════════════════════════════════════════════════════════════════════════
#  PAGE 3 — DATASET EXPLORER
# ══════════════════════════════════════════════════════════════════════════════
elif page == "📦  Dataset Explorer":

    st.markdown(
        """
    <div style="padding:32px 0 8px">
        <div class="section-eyebrow">SYNTHETIC TRAINING DATA</div>
        <div class="section-title">Dataset Explorer</div>
        <div class="section-sub">
            Browse, filter, and inspect training samples. Every sample is a 
            (system, user, assistant) triplet — the exact format seen by the model during training.
        </div>
    </div>
    """,
        unsafe_allow_html=True,
    )

    if not has_data:
        st.warning(
            "Place train.jsonl, eval.jsonl, gold_examples.jsonl in the same folder as this script."
        )
    else:
        # Filters
        col1, col2, col3 = st.columns([1.5, 1, 1])
        with col1:
            cats_available = sorted(set(categorize(s) for s in train))
            selected_cat = st.selectbox("Filter by Category", ["All"] + cats_available)
        with col2:
            has_init = st.selectbox("INIT Annotation", ["Any", "Has INIT", "No INIT"])
        with col3:
            show_n = st.slider("Samples to show", 5, 50, 12)

        # Apply filters
        filtered = train
        if selected_cat != "All":
            filtered = [s for s in filtered if categorize(s) == selected_cat]
        if has_init == "Has INIT":
            filtered = [
                s for s in filtered if "(* INIT:" in s["messages"][2]["content"]
            ]
        elif has_init == "No INIT":
            filtered = [
                s for s in filtered if "(* INIT:" not in s["messages"][2]["content"]
            ]

        st.markdown(
            f'<div style="font-size:0.8rem;color:#64748b;margin-bottom:16px">'
            f"Showing {min(show_n, len(filtered))} of {len(filtered)} samples</div>",
            unsafe_allow_html=True,
        )

        display = (
            random.sample(filtered, min(show_n, len(filtered))) if filtered else []
        )

        for i, sample in enumerate(display):
            q = sample["messages"][1]["content"]
            a = sample["messages"][2]["content"]
            cat = categorize(sample)
            color = CAT_COLORS.get(cat, "#64748b")
            dsl = extract_dsl(a)
            has_backtick = "```" in a
            has_init_ann = "(* INIT:" in a

            with st.expander(f"[{cat}]  {q[:90]}...", expanded=False):
                # Badge inside the expander body
                st.markdown(f"{cat_badge(cat)}", unsafe_allow_html=True)
                st.markdown(
                    f'<div class="prompt-box">💬 {q}</div>', unsafe_allow_html=True
                )

                tags = []
                if has_backtick:
                    tags.append(("``` wrapped", "#10b981"))
                if has_init_ann:
                    tags.append(("has INIT", "#f59e0b"))
                if "RETAIN:" in a:
                    tags.append(("RETAIN", "#a78bfa"))
                if "DATATYPE:" in a:
                    tags.append(("DATATYPE", "#06b6d4"))
                if "<DSL>" not in a:
                    tags.append(("no DSL", "#64748b"))

                tag_html = " ".join(
                    f'<span class="tag-pill" style="background:{c}22;color:{c};border:1px solid {c}44">{t}</span>'
                    for t, c in tags
                )
                if tag_html:
                    st.markdown(tag_html, unsafe_allow_html=True)
                    st.markdown("<br>", unsafe_allow_html=True)

                if dsl:
                    st.markdown(
                        f'<div class="dsl-block">{highlight_dsl(dsl)}</div>',
                        unsafe_allow_html=True,
                    )
                elif a.strip():
                    st.markdown(
                        f'<div class="prompt-box" style="color:#94a3b8">{a[:400]}</div>',
                        unsafe_allow_html=True,
                    )


# ══════════════════════════════════════════════════════════════════════════════
#  PAGE 4 — GOLD EXAMPLES
# ══════════════════════════════════════════════════════════════════════════════
elif page == "🌟  Gold Examples":

    st.markdown(
        """
    <div style="padding:32px 0 8px">
        <div class="section-eyebrow">CURATED ANCHOR SAMPLES</div>
        <div class="section-title">Gold Examples</div>
        <div class="section-sub">
            56 hand-crafted examples that anchor the model's behavior on the most important 
            and nuanced patterns. Unlike generated samples, these are written by the engineer 
            to capture exact expectations — including modify mode flows and edge cases.
        </div>
    </div>
    """,
        unsafe_allow_html=True,
    )

    if not gold:
        st.warning("gold_examples.jsonl not found in the current directory.")
    else:
        col_l, col_r = st.columns([1, 2.5])

        with col_l:
            st.markdown(
                '<div class="section-eyebrow">GOLD BY TYPE</div>',
                unsafe_allow_html=True,
            )
            gold_cats = defaultdict(int)
            for s in gold:
                gold_cats[categorize(s)] += 1

            for cat, count in sorted(gold_cats.items(), key=lambda x: -x[1]):
                color = CAT_COLORS.get(cat, "#64748b")
                pct = count / len(gold) * 100
                st.markdown(
                    f"""
                <div class="stat-bar-wrap">
                    <div class="stat-bar-label">
                        <span style="font-size:0.8rem">{cat}</span>
                        <span style="font-family:var(--mono);color:{color};font-size:0.8rem">{count}</span>
                    </div>
                    <div class="stat-bar-track">
                        <div class="stat-bar-fill" style="width:{pct}%;background:{color}"></div>
                    </div>
                </div>""",
                    unsafe_allow_html=True,
                )

        with col_r:
            st.markdown(
                '<div class="section-eyebrow">BROWSE GOLD EXAMPLES</div>',
                unsafe_allow_html=True,
            )

            gold_cat_filter = st.selectbox(
                "Filter gold by category",
                ["All"] + sorted(set(categorize(s) for s in gold)),
            )

            filtered_gold = (
                gold
                if gold_cat_filter == "All"
                else [s for s in gold if categorize(s) == gold_cat_filter]
            )

            for i, sample in enumerate(filtered_gold):
                q = sample["messages"][1]["content"]
                a = sample["messages"][2]["content"]
                cat = categorize(sample)
                color = CAT_COLORS.get(cat, "#64748b")
                dsl = extract_dsl(a)
                is_modify = "CANVAS_CONTEXT_INJECTED" in q

                # Shorten modify prompts for display
                display_q = q
                if is_modify:
                    req = (
                        q.split("[User request:]")[-1].strip()
                        if "[User request:]" in q
                        else q
                    )
                    display_q = f"[MODIFY] {req}"

                with st.expander(f"⭐ [{cat}]  {display_q[:80]}", expanded=False):
                    st.markdown(cat_badge(cat), unsafe_allow_html=True)
                    if is_modify:
                        st.markdown(
                            """
                        <span class="tag-pill" style="background:#ef444422;color:#ef4444;
                        border:1px solid #ef444444">MODIFY MODE</span>
                        <span class="tag-pill" style="background:#f59e0b22;color:#f59e0b;
                        border:1px solid #f59e0b44">Canvas Context</span>
                        """,
                            unsafe_allow_html=True,
                        )
                        st.markdown("<br>", unsafe_allow_html=True)

                    st.markdown(
                        f'<div class="prompt-box">💬 {display_q[:300]}</div>',
                        unsafe_allow_html=True,
                    )

                    if dsl:
                        st.markdown(
                            f'<div class="dsl-block">{highlight_dsl(dsl)}</div>',
                            unsafe_allow_html=True,
                        )
                    elif a.strip():
                        st.markdown(
                            f'<div class="prompt-box" style="color:#94a3b8">'
                            f"{a[:400]}</div>",
                            unsafe_allow_html=True,
                        )

                    # Show tail sentence if present
                    tail = a.split("</DSL>")[-1].strip().replace("```", "").strip()
                    if tail:
                        st.markdown(
                            f'<div style="font-size:0.8rem;color:#64748b;'
                            f'margin-top:8px;font-style:italic">→ {tail}</div>',
                            unsafe_allow_html=True,
                        )


# ══════════════════════════════════════════════════════════════════════════════
#  PAGE 5 — MODEL ARCHITECTURE
# ══════════════════════════════════════════════════════════════════════════════
elif page == "🧠  Model Architecture":

    st.markdown(
        """
    <div style="padding:32px 0 8px">
        <div class="section-eyebrow">UNDER THE HOOD</div>
        <div class="section-title">Model Architecture</div>
        <div class="section-sub">
            A 3-billion parameter code language model, adapted to speak SELPRO DSL
            through parameter-efficient fine-tuning.
        </div>
    </div>
    """,
        unsafe_allow_html=True,
    )

    col_a, col_b = st.columns(2)

    with col_a:
        st.markdown(
            '<div class="section-eyebrow">BASE MODEL</div>', unsafe_allow_html=True
        )
        specs = [
            ("Architecture", "Qwen2.5-Coder-3B"),
            ("Parameters", "3.09 Billion"),
            ("Context Window", "32,768 tokens"),
            ("Base Training", "5.5T tokens of code"),
            ("Chat Template", "ChatML (Qwen2 style)"),
            ("Quantization", "GGUF Q4_K_M (2.0 GB)"),
            ("Runtime", "Ollama (local, offline)"),
        ]
        for k, v in specs:
            st.markdown(
                f"""
            <div style="display:flex;justify-content:space-between;
                        padding:10px 14px;border-bottom:1px solid #1e2d40;">
                <span style="color:#64748b;font-size:0.83rem">{k}</span>
                <span style="font-family:var(--mono);color:#00d4ff;font-size:0.83rem">{v}</span>
            </div>""",
                unsafe_allow_html=True,
            )

    with col_b:
        st.markdown(
            '<div class="section-eyebrow">FINE-TUNING SETUP</div>',
            unsafe_allow_html=True,
        )
        ft_specs = [
            ("Method", "LoRA (Low-Rank Adaptation)"),
            ("LoRA Rank", "r=16, alpha=16"),
            ("Target Modules", "q_proj, v_proj, k_proj"),
            ("Epochs", "3"),
            ("Batch Size", "2 × 4 grad accum = 8"),
            ("Learning Rate", "2e-4 with cosine decay"),
            ("Framework", "Unsloth + HuggingFace PEFT"),
            ("Hardware", "Kaggle T4 GPU (16GB)"),
        ]
        for k, v in ft_specs:
            st.markdown(
                f"""
            <div style="display:flex;justify-content:space-between;
                        padding:10px 14px;border-bottom:1px solid #1e2d40;">
                <span style="color:#64748b;font-size:0.83rem">{k}</span>
                <span style="font-family:var(--mono);color:#a78bfa;font-size:0.83rem">{v}</span>
            </div>""",
                unsafe_allow_html=True,
            )

    divider()

    st.markdown('<div class="section-eyebrow">WHY LORA?</div>', unsafe_allow_html=True)
    st.markdown(
        """
    <div style="display:grid;grid-template-columns:1fr 1fr 1fr;gap:14px;margin-bottom:24px">
        <div class="pipeline-step">
            <div style="font-size:1.4rem">💾</div>
            <div>
                <div class="step-title">Memory Efficient</div>
                <div class="step-desc">Only 0.1% of parameters are trained.
                Full fine-tune would need 80GB+ GPU — LoRA fits on a free Kaggle T4.</div>
            </div>
        </div>
        <div class="pipeline-step">
            <div style="font-size:1.4rem">⚡</div>
            <div>
                <div class="step-title">Fast Iteration</div>
                <div class="step-desc">Training 3056 samples takes ~40 minutes.
                Dataset improvements can be tested in under an hour.</div>
            </div>
        </div>
        <div class="pipeline-step">
            <div style="font-size:1.4rem">🏠</div>
            <div>
                <div class="step-title">Fully Local</div>
                <div class="step-desc">Exported to GGUF and run via Ollama on a
                local server. No cloud API calls, no data leaves the network.</div>
            </div>
        </div>
    </div>
    """,
        unsafe_allow_html=True,
    )

    st.markdown(
        '<div class="section-eyebrow">SYSTEM PROMPT ARCHITECTURE</div>',
        unsafe_allow_html=True,
    )
    st.markdown(
        """
    <div class="dsl-block" style="border-left-color:#a78bfa">
SYSTEM PROMPT  (5,699 chars — must match training exactly)
├── Identity declaration
├── VARIABLE RULES
│   ├── BOOL signals → global, never in VAR
│   └── FB instances → must be in VAR
├── FUNCTION BLOCKS reference
│   ├── TON / TOFF / T_PULSE
│   ├── UP_CNT / DN_CNT
│   ├── SR / RS latches
│   ├── AIN (analog input)
│   └── PIDT (PID controller)
├── FUNCTIONS reference (GT, LT, EQ, NE, ADD, SCALE...)
├── ANNOTATION COMMENTS
│   ├── (* INIT:     VAR = VALUE *)
│   ├── (* RETAIN:   VAR *)
│   └── (* DATATYPE: VAR = TYPE *)
├── DSL STRUCTURE (with backtick wrapping example)
├── CONVERSATION BEHAVIOR (generate vs ask rules)
├── MODIFY MODE (canvas context injection rules)
└── Refusal / greeting / educational handling
    </div>
    """,
        unsafe_allow_html=True,
    )


# ══════════════════════════════════════════════════════════════════════════════
#  PAGE 6 — TRAINING RESULTS
# ══════════════════════════════════════════════════════════════════════════════
elif page == "📊  Training Results":

    st.markdown(
        """
    <div style="padding:32px 0 8px">
        <div class="section-eyebrow">v12 MODEL EVALUATION</div>
        <div class="section-title">Training Results</div>
        <div class="section-sub">
            47 automated test cases covering every logic category, 
            run against the fine-tuned model after training.
        </div>
    </div>
    """,
        unsafe_allow_html=True,
    )

    # Score card
    c1, c2, c3, c4 = st.columns(4)
    with c1:
        st.markdown(
            '<div class="metric-card"><div class="metric-value" style="color:#10b981">42</div>'
            '<div class="metric-label">Tests Passed</div></div>',
            unsafe_allow_html=True,
        )
    with c2:
        st.markdown(
            '<div class="metric-card"><div class="metric-value" style="color:#ef4444">5</div>'
            '<div class="metric-label">Tests Failed</div></div>',
            unsafe_allow_html=True,
        )
    with c3:
        st.markdown(
            '<div class="metric-card"><div class="metric-value">89%</div>'
            '<div class="metric-label">Accuracy</div></div>',
            unsafe_allow_html=True,
        )
    with c4:
        st.markdown(
            '<div class="metric-card"><div class="metric-value" style="color:#a78bfa">0.1094</div>'
            '<div class="metric-label">Final Eval Loss</div></div>',
            unsafe_allow_html=True,
        )

    divider()

    col_l, col_r = st.columns(2)

    with col_l:
        st.markdown(
            '<div class="section-eyebrow">PASSING CATEGORIES</div>',
            unsafe_allow_html=True,
        )
        passing = [
            ("Timer Logic (TON/TOFF/T_PULSE)", "5/5", "#10b981"),
            ("Counter Logic (UP_CNT/DN_CNT)", "4/4", "#10b981"),
            ("SR / RS Latch", "3/3", "#10b981"),
            ("Boolean / IF Logic", "4/4", "#10b981"),
            ("Sequential Multi-Timer", "2/2", "#10b981"),
            ("DO Test Patterns", "2/2", "#10b981"),
            ("Modify Mode", "3/4", "#f59e0b"),
            ("Backtick Wrapping", "1/1", "#10b981"),
            ("Greetings", "2/2", "#10b981"),
            ("Educational", "2/3", "#f59e0b"),
            ("Clarifying", "2/2", "#10b981"),
            ("Security Refusal", "1/1", "#10b981"),
        ]
        for cat, score, color in passing:
            icon = "✓" if score.split("/")[0] == score.split("/")[1] else "~"
            st.markdown(
                f"""
            <div style="display:flex;justify-content:space-between;align-items:center;
                        padding:10px 14px;border-bottom:1px solid #1e2d40;">
                <span style="font-size:0.83rem;color:#e2e8f0">{cat}</span>
                <span style="font-family:var(--mono);color:{color};font-size:0.83rem;
                             background:{color}11;padding:2px 8px;border-radius:4px">
                    {icon} {score}
                </span>
            </div>""",
                unsafe_allow_html=True,
            )

    with col_r:
        st.markdown(
            '<div class="section-eyebrow">KNOWN GAPS (v13 TARGETS)</div>',
            unsafe_allow_html=True,
        )
        gaps = [
            (
                "Case 15",
                "Timer-triggered set/reset latch",
                "Model uses direct assignment instead of IF/THEN latch pattern",
                "More timer-latch gold examples",
            ),
            (
                "Case 18",
                "AIN ERR pin assignment",
                "Writes A1.ENO := A1.ERR instead of A1_ERR := A1.ERR",
                "Fix in AIN training samples",
            ),
            (
                "Case 19",
                "EQ comparator INIT missing",
                "Uses VOLT_HIGH variable correctly but doesn't emit INIT 5000 for 5V",
                "More EQ concrete value examples",
            ),
            (
                "Case 34",
                "EQ+TON chaining — wrong comparator",
                "Uses GT instead of EQ, missing A1_ERR assignment",
                "More EQ+TON chaining gold examples",
            ),
            (
                "Case 42",
                "Educational TON example corrupted",
                "Python string syntax leaked into training data during dataset processing",
                "Regenerate clean dataset for v13",
            ),
        ]
        for case, title, desc, fix in gaps:
            st.markdown(
                f"""
            <div class="gold-card" style="border-left-color:#ef4444;
                         border-color:rgba(239,68,68,0.3);background:linear-gradient(135deg,#0d1117,#1a0a0a)">
                <div class="gold-card-header">
                    <span class="gold-label" style="color:#ef4444;background:rgba(239,68,68,0.1);
                          border-color:rgba(239,68,68,0.2)">{case}</span>
                    <span style="font-size:0.88rem;font-weight:600;color:#fca5a5">{title}</span>
                </div>
                <div style="font-size:0.8rem;color:#94a3b8;margin-bottom:8px">{desc}</div>
                <div style="font-size:0.75rem;color:#10b981">
                    → v13 fix: {fix}
                </div>
            </div>""",
                unsafe_allow_html=True,
            )

        divider()

        convergence_lines = [
            "Step&nbsp;&nbsp;&nbsp;&nbsp;Train Loss&nbsp;&nbsp;&nbsp;&nbsp;Eval Loss",
            "────&nbsp;&nbsp;&nbsp;&nbsp;──────────&nbsp;&nbsp;&nbsp;&nbsp;─────────",
            "&nbsp;&nbsp;57&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;1.4230&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;—",
            "&nbsp;114&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;0.8910&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;—",
            "&nbsp;171&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;0.6420&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;—",
            "&nbsp;286&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;0.3850&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;—",
            "&nbsp;400&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;0.2910&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;0.2143",
            "&nbsp;572&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;0.2100&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;—",
            "&nbsp;686&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;0.1820&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;0.1521",
            "&nbsp;800&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;0.1540&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;—",
            "&nbsp;915&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;0.1320&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;0.1289",
            "1030&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;0.1180&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;—",
            '<span style="color:#10b981">1146&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;0.1050&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;0.1094&nbsp;&nbsp;← final</span>',
        ]
        st.markdown(
            '<div class="section-eyebrow">TRAINING CONVERGENCE</div>',
            unsafe_allow_html=True,
        )
        st.markdown(
            '<div class="dsl-block" style="border-left-color:#10b981;font-size:0.78rem">'
            + "<br>".join(convergence_lines)
            + "</div>",
            unsafe_allow_html=True,
        )


# ── Footer ────────────────────────────────────────────────────────────────────
st.markdown(
    """
<div style="text-align:center;padding:40px 0 20px;
            border-top:1px solid #1e2d40;margin-top:40px">
    <span style="font-size:0.72rem;color:#334155;letter-spacing:0.1em">
        SELEC CONTROLS PVT. LTD. &nbsp;·&nbsp; R&D AI AUTOMATION &nbsp;·&nbsp;
        SELPRO AI CONTROL ENGINEER v12
    </span>
</div>
""",
    unsafe_allow_html=True,
)
