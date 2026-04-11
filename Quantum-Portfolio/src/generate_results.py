#!/usr/bin/env python3
"""Generate visualization results."""

from bell_state import BellState
from qiskit.visualization import plot_histogram
import matplotlib
matplotlib.use('Agg')  # Non-interactive backend
import matplotlib.pyplot as plt

# Create and simulate
bell = BellState()
counts = bell.simulate(shots=1000)

# Plot and save
fig = plot_histogram(counts, title='Bell State Measurement Results')
plt.savefig('../results/bell_state_results.png', dpi=300, bbox_inches='tight')
print("✅ Results saved to results/bell_state_results.png")
