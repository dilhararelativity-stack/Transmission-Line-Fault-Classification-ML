# ⚡ High-Speed Automated Transmission Line Fault Diagnostics using MATLAB/Simulink & Random Forest Classification

<p align="center">
  <img src="https://img.shields.io/badge/Domain-Power_System_Protection-blue?style=for-the-badge" alt="Domain" />
  <img src="https://img.shields.io/badge/MATLAB-Simulink_Simscape-orange?style=for-the-badge&logo=mathworks&logoColor=white" alt="MATLAB Simulink" />
  <img src="https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python" />
  <img src="https://img.shields.io/badge/Scikit--Learn-Random_Forest-F7931E?style=for-the-badge&logo=scikit-learn&logoColor=white" alt="Scikit-Learn" />
  <img src="https://img.shields.io/badge/Classification_Accuracy-High_Precision-brightgreen?style=for-the-badge" alt="Accuracy" />
</p>

An end-to-end intelligent protection framework integrating a high-fidelity 3-phase distributed transmission line simulation with supervised ensemble learning (Random Forest) for real-time, automated fault detection and multi-class classification across 12 distinct power system operating states.

---

## 📌 Executive Summary

Modern power grids face severe stability and equipment degradation risks from unscheduled transmission line faults. Traditional distance and overcurrent protection relays can experience delayed response times or false tripping under high fault resistance ($R_f$) and variable fault inception conditions.

This repository demonstrates a complete digital twin and machine learning diagnostic pipeline:
* **Physics-Based Grid Simulation:** A high-voltage three-phase network modeled using distributed parameter transmission line blocks in **MATLAB/Simulink (Simscape Electrical)**.
* **Automated Data Harvesting:** Automated batch simulations sweeping across diverse operating regimes, fault inception angles ($0^\circ - 360^\circ$), fault resistance boundaries ($0.1\,\Omega - 50\,\Omega$), and transmission distances.
* **Feature Extraction & Multi-Class ML:** Coordinated extraction of three-phase instantaneous voltages ($V_a, V_b, V_c$) and line currents ($I_a, I_b, I_c$) evaluated using an optimized **Random Forest Classifier** implemented in Python and MATLAB.

---

## 🏗️ System Architecture & Workflow

```text
┌────────────────────────────────────────────────────────┐
│     3-Phase Distributed Transmission Line Model        │
│          (Simulink / Simscape Electrical)              │
└──────────────────────────┬─────────────────────────────┘
                           │
                           ▼
┌────────────────────────────────────────────────────────┐
│  Automated Parametric Sweep Engine (Varying Rf, Dist)  │
└──────────────────────────┬─────────────────────────────┘
                           │
                           ▼
┌────────────────────────────────────────────────────────┐
│      Dynamic Feature Acquisition: [Va, Vb, Vc, Ia, Ib, Ic] │
└──────────────────────────┬─────────────────────────────┘
                           │
                           ▼
┌────────────────────────────────────────────────────────┐
│  Stratified Preprocessing & Standardization (Z-score)  │
└──────────────────────────┬─────────────────────────────┘
                           │
                           ▼
┌────────────────────────────────────────────────────────┐
│    Ensemble Random Forest Classifier (n_trees=100)     │
└──────────────────────────┬─────────────────────────────┘
                           │
                           ▼
┌────────────────────────────────────────────────────────┐
│ Real-Time Output: 12-Class Fault & Health Categorization│
└────────────────────────────────────────────────────────┘
