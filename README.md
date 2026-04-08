# 📈 Quantum Portfolio Optimizer (VQE)

## 🎯 Objective
Demonstrate **Variational Quantum Eigensolver (VQE)** applied to real-world financial optimization. This project maps portfolio risk minimization to a quantum Hamiltonian and solves it using a hybrid quantum-classical loop.

## 🧠 Technical Highlights
- **Zero External Simulators:** Implements state-vector evolution, Pauli operators, and expectation values from scratch using `numpy`.
- **QUBO/Ising Mapping:** Translates covariance matrices and budget constraints into quantum observables ($Z_i$, $Z_iZ_j$).
- **Hybrid Optimization:** Combines a parameterized quantum circuit (Ry ansatz) with classical gradient descent.
- **Mobile-First:** Fully optimized to run on resource-constrained environments (Termux/Android).

## 📊 Financial Context
Minimizes: $w^T \Sigma w - \mu R^T w + \lambda(\sum w_i - 1)^2$  
Where $\Sigma$ = covariance matrix, $R$ = expected returns, $\lambda$ = budget penalty.

## 🚀 Run Locally
```bash
pip install numpy
python quantum_portfolio.py
```

## 💼 Use Cases for Clients
- Algorithmic Trading Strategy Backtesting
- Risk-Adjusted Asset Allocation Engines
- Educational Demos for Quantitative Finance Teams

---
*Built by Evan | Quantum Computing & Financial Engineering*# Meu Projeto
