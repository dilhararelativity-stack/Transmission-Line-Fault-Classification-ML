# ⚡ Transmission Line Fault Classification using MATLAB Simulink & Machine Learning

An end-to-end engineering pipeline combining physical 3-phase power transmission simulation with supervised machine learning (Random Forest) for automated fault detection and classification across 12 distinct operating states.

---

## 📌 Project Overview
* **Power System Modeling:** Modeled a 3-phase distributed parameter transmission line system in **MATLAB/Simulink**.
* **Automated Data Pipeline:** Programmed automated parametric simulations across varying fault types, fault resistances, and line locations to record dynamic 3-phase voltages ($V_{abc}$) and currents ($I_{abc}$).
* **Classifier:** **Random Forest Classifier** implemented in Python (Scikit-Learn) and MATLAB for real-time transient classification.

---

## 🔍 Classified Fault Classes (12 Classes)

| Class | State / Fault Description | Category | Accuracy |
| :---: | :--- | :--- | :---: |
| **0** | Normal Operating State | Healthy | **100.0%** |
| **1** | Phase A to Ground (AG) | Single Line-to-Ground | **100.0%** |
| **2** | Phase B to Ground (BG) | Single Line-to-Ground | **100.0%** |
| **3** | Phase C to Ground (CG) | Single Line-to-Ground | **100.0%** |
| **4** | Phase A to B (AB) | Line-to-Line | **100.0%** |
| **5** | Phase B to C (BC) | Line-to-Line | **100.0%** |
| **6** | Phase C to A (CA) | Line-to-Line | **100.0%** |
| **7** | Phase A-B to Ground (ABG) | Double Line-to-Ground | **100.0%** |
| **8** | Phase B-C to Ground (BCG) | Double Line-to-Ground | **100.0%** |
| **9** | Phase C-A to Ground (CAG) | Double Line-to-Ground | **100.0%** |
| **10** | Three Phase (ABC) | Symmetrical | Balanced |
| **11** | Three Phase Ground (ABCG) | Symmetrical Ground | Balanced |

---

## 📊 Key Highlights & Results
* **100% Accuracy** across all asymmetrical fault categories (LG, LL, LLG).
* Physical verification of zero sequence characteristics during balanced three-phase faults.
* Instantaneous classification suitable for next-generation digital protection and smart grid relaying.

---

## 🛠️ Tech Stack & Tools
* **Modeling & Simulation:** MATLAB & Simulink (Simscape Electrical)
* **Data Science & ML:** Python, Pandas, Scikit-Learn, Matplotlib, Seaborn
* **Algorithm:** Random Forest Classifier (100 Trees)
