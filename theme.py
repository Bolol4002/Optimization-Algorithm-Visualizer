"""
AMOLED Monochromatic Theme — shared across all pages.
Pure black, white accents, subtle grays, glowing elements.
"""

import streamlit as st
import matplotlib.pyplot as plt
import matplotlib as mpl

# ── Color palette ─────────────────────────────────────────────────────────────
BLACK       = "#000000"
DARK_BG     = "#0a0a0a"
CARD_BG     = "#111111"
BORDER      = "#1a1a1a"
SURFACE     = "#161616"
MUTED       = "#555555"
SUBTLE      = "#888888"
TEXT        = "#e0e0e0"
WHITE       = "#ffffff"
ACCENT      = "#ffffff"     # monochromatic — white is the accent
ACCENT_DIM  = "#aaaaaa"
GLOW        = "rgba(255,255,255,0.06)"
GLOW_STRONG = "rgba(255,255,255,0.12)"

# Plot line colors — monochromatic palette with subtle variation
PLOT_COLORS = ["#ffffff", "#888888", "#cccccc", "#555555", "#dddddd"]
PLOT_ACCENT = "#ffffff"

def inject_css():
    """Inject the full AMOLED CSS override into the Streamlit page."""
    st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@300;400;500;700&family=Inter:wght@300;400;500;600;700;800;900&display=swap');

    /* ── ROOT OVERRIDE ─────────────────────────────────────────── */
    :root {
        color-scheme: dark;
    }

    .stApp, [data-testid="stAppViewContainer"], [data-testid="stApp"] {
        background-color: #000000 !important;
        color: #e0e0e0 !important;
        font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif !important;
    }

    /* ── HEADER / TOOLBAR ──────────────────────────────────────── */
    [data-testid="stHeader"], header {
        background-color: #000000 !important;
        border-bottom: 1px solid #111111 !important;
    }
    [data-testid="stToolbar"] {
        display: none !important;
    }

    /* ── SIDEBAR ───────────────────────────────────────────────── */
    [data-testid="stSidebar"], [data-testid="stSidebar"] > div {
        background-color: #050505 !important;
        border-right: 1px solid #161616 !important;
    }
    [data-testid="stSidebar"] * {
        color: #cccccc !important;
    }
    [data-testid="stSidebar"] h1, [data-testid="stSidebar"] h2,
    [data-testid="stSidebar"] h3 {
        color: #ffffff !important;
        font-family: 'Inter', sans-serif !important;
        font-weight: 700 !important;
        letter-spacing: -0.02em;
    }
    [data-testid="stSidebar"] .stSlider label,
    [data-testid="stSidebar"] .stSelectbox label,
    [data-testid="stSidebar"] .stNumberInput label,
    [data-testid="stSidebar"] .stTextInput label,
    [data-testid="stSidebar"] .stRadio label {
        color: #999999 !important;
        font-size: 0.8rem !important;
        text-transform: uppercase !important;
        letter-spacing: 0.08em !important;
        font-weight: 500 !important;
    }

    /* ── TYPOGRAPHY ────────────────────────────────────────────── */
    h1 {
        color: #ffffff !important;
        font-family: 'Inter', sans-serif !important;
        font-weight: 900 !important;
        letter-spacing: -0.03em !important;
        font-size: 2.8rem !important;
        text-shadow: 0 0 40px rgba(255,255,255,0.08);
    }
    h2, h3 {
        color: #ffffff !important;
        font-family: 'Inter', sans-serif !important;
        font-weight: 700 !important;
        letter-spacing: -0.02em !important;
    }
    h2 { font-size: 1.6rem !important; }
    h3 { font-size: 1.2rem !important; }

    p, li, span, div {
        font-family: 'Inter', sans-serif !important;
    }

    /* ── CODE / MONO TEXT ──────────────────────────────────────── */
    code, pre, .stCode, [data-testid="stCode"] {
        font-family: 'JetBrains Mono', 'Fira Code', monospace !important;
        background-color: #0a0a0a !important;
        color: #cccccc !important;
        border: 1px solid #1a1a1a !important;
    }

    /* ── MAIN CONTENT ──────────────────────────────────────────── */
    [data-testid="stMainBlockContainer"], .main .block-container {
        background-color: #000000 !important;
        padding-top: 2rem !important;
    }

    /* ── BUTTONS ───────────────────────────────────────────────── */
    .stButton > button {
        background-color: #ffffff !important;
        color: #000000 !important;
        border: none !important;
        border-radius: 8px !important;
        font-weight: 700 !important;
        font-family: 'Inter', sans-serif !important;
        letter-spacing: 0.02em !important;
        text-transform: uppercase !important;
        font-size: 0.85rem !important;
        padding: 0.6rem 1.5rem !important;
        transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1) !important;
        box-shadow: 0 0 20px rgba(255,255,255,0.1) !important;
    }
    .stButton > button:hover {
        background-color: #cccccc !important;
        box-shadow: 0 0 30px rgba(255,255,255,0.2) !important;
        transform: translateY(-1px);
    }
    .stButton > button:active {
        background-color: #aaaaaa !important;
        transform: translateY(0px);
    }

    /* ── DOWNLOAD BUTTON ──────────────────────────────────────── */
    .stDownloadButton > button {
        background-color: transparent !important;
        color: #ffffff !important;
        border: 1px solid #333333 !important;
        border-radius: 8px !important;
        font-weight: 600 !important;
        transition: all 0.3s ease !important;
    }
    .stDownloadButton > button:hover {
        border-color: #ffffff !important;
        box-shadow: 0 0 15px rgba(255,255,255,0.1) !important;
    }

    /* ── METRICS ───────────────────────────────────────────────── */
    [data-testid="stMetric"], [data-testid="metric-container"] {
        background-color: #0a0a0a !important;
        border: 1px solid #1a1a1a !important;
        border-radius: 12px !important;
        padding: 1.2rem !important;
        transition: all 0.3s ease !important;
    }
    [data-testid="stMetric"]:hover, [data-testid="metric-container"]:hover {
        border-color: #333333 !important;
        box-shadow: 0 0 20px rgba(255,255,255,0.04) !important;
    }
    [data-testid="stMetricLabel"] {
        color: #666666 !important;
        font-size: 0.75rem !important;
        text-transform: uppercase !important;
        letter-spacing: 0.1em !important;
        font-weight: 600 !important;
    }
    [data-testid="stMetricValue"] {
        color: #ffffff !important;
        font-family: 'JetBrains Mono', monospace !important;
        font-weight: 700 !important;
        font-size: 1.8rem !important;
    }
    [data-testid="stMetricDelta"] {
        color: #888888 !important;
        font-family: 'JetBrains Mono', monospace !important;
    }

    /* ── DATAFRAMES ────────────────────────────────────────────── */
    [data-testid="stDataFrame"], .stDataFrame {
        border: 1px solid #1a1a1a !important;
        border-radius: 12px !important;
        overflow: hidden !important;
    }
    [data-testid="stDataFrame"] * {
        background-color: #0a0a0a !important;
        color: #cccccc !important;
        border-color: #161616 !important;
    }

    /* ── INPUTS (sliders, number, text, select) ────────────────── */
    .stSlider > div > div > div {
        background-color: #333333 !important;
    }
    .stSlider [data-testid="stThumbValue"] {
        color: #ffffff !important;
        font-family: 'JetBrains Mono', monospace !important;
    }
    .stTextInput > div > div > input,
    .stNumberInput > div > div > input {
        background-color: #0a0a0a !important;
        color: #ffffff !important;
        border: 1px solid #222222 !important;
        border-radius: 8px !important;
        font-family: 'JetBrains Mono', monospace !important;
    }
    .stTextInput > div > div > input:focus,
    .stNumberInput > div > div > input:focus {
        border-color: #555555 !important;
        box-shadow: 0 0 10px rgba(255,255,255,0.05) !important;
    }
    .stSelectbox > div > div {
        background-color: #0a0a0a !important;
        border: 1px solid #222222 !important;
        border-radius: 8px !important;
    }

    /* ── INFO / WARNING / SUCCESS / ERROR ──────────────────────── */
    [data-testid="stAlert"], .stAlert {
        background-color: #0a0a0a !important;
        border: 1px solid #1a1a1a !important;
        border-radius: 10px !important;
        color: #aaaaaa !important;
    }
    .stAlert a { color: #ffffff !important; }

    /* ── EXPANDER ──────────────────────────────────────────────── */
    [data-testid="stExpander"] {
        background-color: #0a0a0a !important;
        border: 1px solid #1a1a1a !important;
        border-radius: 12px !important;
    }
    [data-testid="stExpander"] summary {
        color: #aaaaaa !important;
        font-weight: 600 !important;
    }
    [data-testid="stExpander"] summary:hover {
        color: #ffffff !important;
    }

    /* ── TABS ──────────────────────────────────────────────────── */
    .stTabs [data-baseweb="tab-list"] {
        border-bottom: 1px solid #1a1a1a !important;
        gap: 0 !important;
    }
    .stTabs [data-baseweb="tab"] {
        background-color: transparent !important;
        color: #666666 !important;
        border: none !important;
        font-weight: 600 !important;
        padding: 0.8rem 1.5rem !important;
        transition: all 0.2s ease !important;
    }
    .stTabs [data-baseweb="tab"]:hover {
        color: #ffffff !important;
    }
    .stTabs [aria-selected="true"] {
        color: #ffffff !important;
        border-bottom: 2px solid #ffffff !important;
    }
    .stTabs [data-baseweb="tab-panel"] {
        background-color: #000000 !important;
    }

    /* ── PAGE LINKS ────────────────────────────────────────────── */
    a, .stPageLink a {
        color: #aaaaaa !important;
        text-decoration: none !important;
        transition: color 0.2s ease !important;
    }
    a:hover, .stPageLink a:hover {
        color: #ffffff !important;
    }

    /* ── DIVIDER ───────────────────────────────────────────────── */
    hr {
        border-color: #161616 !important;
        opacity: 0.5;
    }

    /* ── SPINNER ───────────────────────────────────────────────── */
    .stSpinner > div {
        border-top-color: #ffffff !important;
    }

    /* ── FILE UPLOADER ─────────────────────────────────────────── */
    [data-testid="stFileUploader"] {
        background-color: #0a0a0a !important;
        border: 1px dashed #333333 !important;
        border-radius: 12px !important;
    }

    /* ── RADIO ─────────────────────────────────────────────────── */
    .stRadio > div {
        background-color: transparent !important;
    }

    /* ── SCROLLBAR ─────────────────────────────────────────────── */
    ::-webkit-scrollbar {
        width: 6px;
        height: 6px;
    }
    ::-webkit-scrollbar-track {
        background: #000000;
    }
    ::-webkit-scrollbar-thumb {
        background: #222222;
        border-radius: 3px;
    }
    ::-webkit-scrollbar-thumb:hover {
        background: #444444;
    }

    /* ── CUSTOM CARD CONTAINER ─────────────────────────────────── */
    .amoled-card {
        background-color: #0a0a0a;
        border: 1px solid #1a1a1a;
        border-radius: 16px;
        padding: 2rem;
        margin: 0.8rem 0;
        transition: all 0.4s cubic-bezier(0.4, 0, 0.2, 1);
    }
    .amoled-card:hover {
        border-color: #333333;
        box-shadow: 0 0 30px rgba(255,255,255,0.03);
    }
    .amoled-card h3 {
        margin-top: 0 !important;
        margin-bottom: 0.5rem !important;
    }
    .amoled-card .card-tag {
        display: inline-block;
        background: #161616;
        color: #888888;
        font-size: 0.65rem;
        font-weight: 600;
        letter-spacing: 0.12em;
        text-transform: uppercase;
        padding: 0.25rem 0.7rem;
        border-radius: 100px;
        margin-bottom: 0.8rem;
    }
    .amoled-card .card-description {
        color: #777777;
        font-size: 0.9rem;
        line-height: 1.6;
    }
    .amoled-card .card-feature {
        color: #555555;
        font-size: 0.8rem;
        line-height: 1.8;
    }
    .amoled-card .card-feature span {
        color: #aaaaaa;
    }

    /* ── HERO SECTION ──────────────────────────────────────────── */
    .hero-title {
        font-family: 'Inter', sans-serif !important;
        font-weight: 900 !important;
        font-size: 3.5rem !important;
        letter-spacing: -0.04em;
        color: #ffffff;
        line-height: 1.1;
        margin-bottom: 0.5rem;
        text-shadow: 0 0 60px rgba(255,255,255,0.1);
    }
    .hero-subtitle {
        font-family: 'Inter', sans-serif !important;
        font-weight: 400;
        font-size: 1.1rem;
        color: #555555;
        letter-spacing: 0.02em;
        margin-bottom: 2.5rem;
    }
    .hero-badge {
        display: inline-block;
        background: #0a0a0a;
        border: 1px solid #222222;
        color: #888888;
        font-size: 0.7rem;
        font-weight: 600;
        letter-spacing: 0.15em;
        text-transform: uppercase;
        padding: 0.35rem 1rem;
        border-radius: 100px;
        margin-bottom: 1.5rem;
    }

    /* ── STATUS BADGE ──────────────────────────────────────────── */
    .status-solved {
        display: inline-block;
        background: #0a1a0a;
        border: 1px solid #1a3a1a;
        color: #4a8a4a;
        font-size: 0.75rem;
        font-weight: 700;
        padding: 0.2rem 0.6rem;
        border-radius: 6px;
    }
    .status-unsolved {
        display: inline-block;
        background: #1a0a0a;
        border: 1px solid #3a1a1a;
        color: #8a4a4a;
        font-size: 0.75rem;
        font-weight: 700;
        padding: 0.2rem 0.6rem;
        border-radius: 6px;
    }

    /* ── SUBTLE GRID BACKGROUND ────────────────────────────────── */
    .grid-bg {
        background-image:
            linear-gradient(rgba(255,255,255,0.02) 1px, transparent 1px),
            linear-gradient(90deg, rgba(255,255,255,0.02) 1px, transparent 1px);
        background-size: 40px 40px;
    }

    /* ── ANIMATIONS ────────────────────────────────────────────── */
    @keyframes fadeIn {
        from { opacity: 0; transform: translateY(10px); }
        to { opacity: 1; transform: translateY(0); }
    }
    .amoled-card {
        animation: fadeIn 0.5s ease-out forwards;
    }
    .amoled-card:nth-child(2) { animation-delay: 0.1s; }
    .amoled-card:nth-child(3) { animation-delay: 0.2s; }
    .amoled-card:nth-child(4) { animation-delay: 0.3s; }

    </style>
    """, unsafe_allow_html=True)


def setup_matplotlib():
    """Configure matplotlib for AMOLED monochrome aesthetic."""
    plt.rcParams.update({
        "figure.facecolor":    BLACK,
        "axes.facecolor":      "#0a0a0a",
        "axes.edgecolor":      "#222222",
        "axes.labelcolor":     "#888888",
        "axes.grid":           True,
        "grid.color":          "#1a1a1a",
        "grid.alpha":          0.6,
        "grid.linewidth":      0.5,
        "text.color":          "#cccccc",
        "xtick.color":         "#666666",
        "ytick.color":         "#666666",
        "xtick.labelsize":     9,
        "ytick.labelsize":     9,
        "legend.facecolor":    "#0a0a0a",
        "legend.edgecolor":    "#222222",
        "legend.fontsize":     9,
        "legend.labelcolor":   "#aaaaaa",
        "figure.dpi":          100,
        "savefig.dpi":         150,
        "lines.linewidth":     1.8,
        "font.family":         "sans-serif",
        "font.size":           10,
        "axes.titlesize":      12,
        "axes.titleweight":    "bold",
        "axes.titlecolor":     "#ffffff",
        "axes.labelsize":      10,
        "axes.labelweight":    "medium",
    })


def apply_theme():
    """One-call setup: inject CSS + configure matplotlib."""
    inject_css()
    setup_matplotlib()


def card(tag: str, title: str, description: str, features: list[str]) -> str:
    """Return HTML for a styled AMOLED card."""
    features_html = "".join(
        f'<div class="card-feature">→ <span>{f}</span></div>' for f in features
    )
    return f"""
    <div class="amoled-card">
        <div class="card-tag">{tag}</div>
        <h3>{title}</h3>
        <div class="card-description">{description}</div>
        <div style="margin-top: 1rem;">{features_html}</div>
    </div>
    """
