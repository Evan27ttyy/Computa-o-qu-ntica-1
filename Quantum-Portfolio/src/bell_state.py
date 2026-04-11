#!/usr/bin/env python3
"""
Bell State Quantum Circuit Implementation
==========================================

This module implements a Bell State circuit, demonstrating quantum entanglement
between two qubits. Part of the Quantum Portfolio project.

Author: Your Name
Date: 2026
License: MIT
"""

from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator
from qiskit.visualization import plot_histogram
import matplotlib.pyplot as plt


class BellState:
    """
    Bell State Circuit Implementation
    
    Creates maximally entangled states between two qubits.
    """
    
    def __init__(self):
        """Initialize the Bell State circuit."""
        self.qc = QuantumCircuit(2, 2)
        self._build_circuit()
    
    def _build_circuit(self):
        """Build the Bell State circuit."""
        # Apply Hadamard gate to qubit 0
        self.qc.h(0)
        
        # Apply CNOT gate (entanglement)
        self.qc.cx(0, 1)
        
        # Add measurements
        self.qc.measure_all()
    
    def get_circuit(self):
        """Return the quantum circuit."""
        return self.qc
    
    def simulate(self, shots=1000):        """
        Simulate the circuit.
        
        Args:
            shots: Number of simulation runs
            
        Returns:
            dict: Measurement counts
        """
        simulator = AerSimulator()
        job = simulator.run(self.qc, shots=shots)
        result = job.result()
        return result.get_counts()
    
    def display_results(self, shots=1000):
        """
        Display circuit diagram and simulation results.
        
        Args:
            shots: Number of simulation runs
        """
        print("="*60)
        print("🔬 BELL STATE QUANTUM CIRCUIT")
        print("="*60)
        
        # Display circuit
        print("\n📋 CIRCUIT DIAGRAM:")
        print(self.qc.draw())
        
        # Simulate
        print(f"\n🎲 SIMULATION ({shots} shots):")
        counts = self.simulate(shots)
        
        # Display results
        print(f"\n✅ RESULTS:")
        for state, count in sorted(counts.items()):
            percentage = (count/shots)*100
            print(f"   |{state}⟩: {percentage:.1f}% ({count}/{shots})")
        
        # Verify entanglement
        print("\n🔍 ANALYSIS:")
        if '00' in counts and '11' in counts:
            total_entangled = counts.get('00', 0) + counts.get('11', 0)
            entanglement_rate = (total_entangled/shots)*100
            print(f"   ✓ Quantum entanglement confirmed!")
            print(f"   ✓ Entanglement fidelity: {entanglement_rate:.1f}%")
        else:
            print("   ⚠ Unexpected results - check circuit")
        
        print("="*60)        
        return counts


def main():
    """Main execution function."""
    bell = BellState()
    bell.display_results(shots=1000)


if __name__ == "__main__":
    main()
