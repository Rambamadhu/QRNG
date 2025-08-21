import streamlit as st
from qiskit import QuantumCircuit, transpile
from qiskit_aer import Aer
from qiskit.visualization import plot_bloch_vector
import numpy as np
import matplotlib.pyplot as plt
import time

st.set_page_config(page_title="Quantum RNG", layout="centered")

# --- QRNG Function ---
def qrng(num_bits: int = 8) -> int:
    qc = QuantumCircuit(num_bits, num_bits)
    qc.h(range(num_bits))
    qc.measure(range(num_bits), range(num_bits))
    backend = Aer.get_backend("qasm_simulator")
    tqc = transpile(qc, backend)
    result = backend.run(tqc, shots=1, memory=True).result()
    bitstring = result.get_memory()[0][::-1]
    return int(bitstring, 2)

# --- CSS Styling (background + animations) ---
st.markdown(
    """
    <style>
    body {
        background-image: url('https://quantum-computing.ibm.com/composer-bg.svg');
        background-size: cover;
        background-repeat: no-repeat;
        background-attachment: fixed;
        opacity: 0.95;
    }
    .random-number {
        font-size: 36px;
        color: #00ffcc;
        font-weight: bold;
        text-shadow: 2px 2px 10px #000000;
        margin-top: 20px;
        animation: throw 0.8s ease-out forwards;
    }
    @keyframes throw {
        0%   { transform: translateX(0px) translateY(0px) scale(0.5); opacity: 0; }
        40%  { transform: translateX(40px) translateY(-40px) scale(1.2); opacity: 1; }
        100% { transform: translateX(100px) translateY(-20px) scale(1.0); opacity: 1; }
    }
    </style>
    """,
    unsafe_allow_html=True
)

# --- Title ---
st.title("🎲 Quantum Random Number Generator")

st.subheader("Bloch Sphere")

# --- Function to draw Bloch sphere with given angle and MEDIUM size ---
def draw_bloch(theta: float, phi: float):
    x = np.sin(theta) * np.cos(phi)
    y = np.sin(theta) * np.sin(phi)
    z = np.cos(theta)
    fig = plot_bloch_vector([x, y, z])
    fig.set_size_inches(4, 4)   # <-- MEDIUM SIZE Bloch sphere
    return fig

# Initial Bloch sphere
fig = draw_bloch(theta=np.pi/2, phi=0)
bloch_plot = st.pyplot(fig)

# --- Button to Generate Random Number ---
if st.button("✨ Generate Random Number"):
    # Animate spin quickly (~1.5s)
    for phi in np.linspace(0, 4*np.pi, 15):
        fig = draw_bloch(theta=np.pi/2, phi=phi)
        bloch_plot.pyplot(fig)
        time.sleep(0.1)

    # Generate quantum random number immediately
    rand_num = qrng(8)
    
    # Display number with "throw" effect
    st.markdown(f"<div class='random-number'>Random Number: {rand_num}</div>", unsafe_allow_html=True)
