"""
Home — Optimization Algorithm Visualizer
AMOLED Monochromatic Design
"""

import streamlit as st
from theme import apply_theme, card

st.set_page_config(page_title="Optimization Visualizer", layout="wide", page_icon="⬡")
apply_theme()

# ── Hero ──────────────────────────────────────────────────────────────────────
st.markdown('<div class="hero-badge">⬡ OPTIMIZATION TOOLKIT</div>', unsafe_allow_html=True)
st.markdown('<div class="hero-title">Algorithm<br>Visualizer</div>', unsafe_allow_html=True)
st.markdown('<div class="hero-subtitle">Interactive exploration of four optimization algorithms — watch them think.</div>', unsafe_allow_html=True)

# ── Cards ─────────────────────────────────────────────────────────────────────
col1, col2 = st.columns(2, gap="medium")

with col1:
    st.markdown(card(
        tag="01 · GRADIENT METHODS",
        title="Unconstrained Minimization",
        description="Compare three gradient-based optimizers on any 2D function in real time.",
        features=[
            "Steepest Descent, Newton's Method, Conjugate Gradient",
            "Live contour trajectories & convergence plots",
            "Custom function input with SymPy syntax",
        ]
    ), unsafe_allow_html=True)
    st.page_link("pages/1_Unconstrained_Minimization.py", label="LAUNCH  →", icon="◾")

    st.markdown("<div style='height: 0.5rem'></div>", unsafe_allow_html=True)

    st.markdown(card(
        tag="03 · EVOLUTIONARY",
        title="Genetic Algorithm",
        description="Solve the 0/1 Knapsack problem — watch populations evolve toward optimal packing.",
        features=[
            "Adjustable population size, mutation & crossover rates",
            "Live diversity & convergence tracking",
            "Chromosome heatmap visualization",
        ]
    ), unsafe_allow_html=True)
    st.page_link("pages/3_Genetic_Algorithm.py", label="LAUNCH  →", icon="◾")

with col2:
    st.markdown(card(
        tag="02 · MULTI-OBJECTIVE",
        title="Pareto Front",
        description="Explore trade-offs in multi-objective optimization — find the best compromises.",
        features=[
            "Upload CSV or use built-in smartphone dataset",
            "Choose any two objectives & directions",
            "Pareto-optimal solution highlighting & export",
        ]
    ), unsafe_allow_html=True)
    st.page_link("pages/2_Pareto_Front.py", label="LAUNCH  →", icon="◾")

    st.markdown("<div style='height: 0.5rem'></div>", unsafe_allow_html=True)

    st.markdown(card(
        tag="04 · METAHEURISTIC",
        title="Simulated Annealing",
        description="Schedule 10 exams into time slots — watch clashes melt away as temperature drops.",
        features=[
            "Adjustable cooling schedule & temperature",
            "Clash convergence & acceptance rate plots",
            "Per-student clash analysis",
        ]
    ), unsafe_allow_html=True)
    st.page_link("pages/4_Simulated_Annealing.py", label="LAUNCH  →", icon="◾")

# ── Footer ────────────────────────────────────────────────────────────────────
st.markdown("<div style='height: 3rem'></div>", unsafe_allow_html=True)
st.markdown(
    '<div style="text-align:center; color:#333333; font-size:0.7rem; letter-spacing:0.1em; text-transform:uppercase;">'
    'Built with Streamlit · Pure Black Edition'
    '</div>',
    unsafe_allow_html=True,
)
