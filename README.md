# Computational Physics Projects

This repository contains the Python numerical solvers, simulation scripts, and figure datasets for the research paper:

**Title:** *Quantum Wave Packet Dynamics: Simulating Particle-in-a-Box States using Numerical Matrix Methods*  
**Author:** Hussain Shaikh

---

## Repository File Guide

### 1. Matrix Solver & Barrier Scattering Scripts
* **`matrix_solver.py` & `matrix_solver_v2.py`:** Core Finite Difference Method (FDM) solvers constructing the tridiagonal Hamiltonian matrix and unitary time-evolution operator $\hat{U}(\Delta t) = \exp(-i\hat{H}\Delta t)$.
* **`quantum_scattering.py`:** Simulates wave packet scattering and quantum tunneling across the central rectangular potential barrier.
* **`quantum_data_generator.py`:** Generates transmission ($T$) and reflection ($R$) probability coefficients across varying potential barrier heights ($V_{\max}$).

### 2. Quantum Revival & Dispersion Scripts
* **`quantum_revival.py`:** Tracks long-term phase dispersion, survival probability $F(t)$, and the constructive fractional revival peak at $t = 1.416$.
* **`quantum_data_generator_2.py`:** Automated batch script for computing revival fidelity metrics.

### 3. Generated Figures
* **`Figure_1_matrix.png` & `Figure_2_matrix.png`:** Initial Gaussian wave packet state and time-evolved spatial profiles.
* **`Figure_1_4_quantum.png` & `Figure_3_matrix.png`:** Real-time barrier scattering, transmission, and boundary reflection profiles.
* **`Figure_1_revival.png`:** Survival probability $F(t)$ plot highlighting the fractional quantum revival peak at $t = 1.416$.

---

## Requirements
* Python 3.x
* `numpy`
* `scipy`
* `matplotlib`
