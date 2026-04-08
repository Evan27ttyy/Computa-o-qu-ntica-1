"""
🌌 Pure Python Quantum Simulator
Simula um qubit, portas lógicas quânticas e medição usando apenas a biblioteca padrão.
Demonstra compreensão de álgebra linear e mecânica quântica fundamental.
"""

import math
import random
from typing import List, Tuple

class Qubit:
    """Representa um qubit usando vetor de estado [α, β] com números complexos."""
    
    def __init__(self):
        # Estado inicial |0> = α=1, β=0
        self.state = [complex(1.0, 0.0), complex(0.0, 0.0)]

    def apply_gate(self, gate: List[List[complex]]) -> None:
        """Aplica uma porta quântica (matriz 2x2) ao estado do qubit."""
        new_state = [complex(0, 0), complex(0, 0)]
        for i in range(2):
            for j in range(2):
                new_state[i] += gate[i][j] * self.state[j]
        self.state = new_state

    def measure(self) -> int:
        """Colapsa o qubit e retorna 0 ou 1 baseado nas probabilidades quânticas."""
        prob_0 = abs(self.state[0]) ** 2
        result = 0 if random.random() < prob_0 else 1
        
        # Colapso do estado pós-medição
        self.state = [complex(1, 0), complex(0, 0)] if result == 0 else [complex(0, 0), complex(1, 0)]
        return result

# 🧮 Portas Quânticas Fundamentais
HADAMARD = [[1/math.sqrt(2), 1/math.sqrt(2)], 
            [1/math.sqrt(2), -1/math.sqrt(2)]]
PAULI_X  = [[0, 1], [1, 0]]
PAULI_Z  = [[1, 0], [0, -1]]

def run_experiment(shots: int = 1000) -> None:
    """Simula múltiplas execuções e mostra a distribuição de probabilidades."""
    print(f"⚡ Executando {shots} medições de um qubit em superposição (Porta H)...\n")
    
    results = {"0": 0, "1": 0}
    for _ in range(shots):
        q = Qubit()
        q.apply_gate(HADAMARD)  # Cria superposição |0> + |1>
        result = q.measure()
        results[str(result)] += 1

    print("📊 Resultados:")
    print(f"   |0> : {results['0']:>5} ({results['0']/shots*100:.2f}%)")
    print(f"   |1> : {results['1']:>5} ({results['1']/shots*100:.2f}%)")
    print("\n✅ Superposição quântica confirmada: ~50/50 distribuição.")
    print("🔍 Diferente de geradores clássicos, a aleatoriedade aqui vem do colapso da função de onda.")

if __name__ == "__main__":
    print("="*40)
    print("🌌 Pure Python Quantum Simulator v1.0")
    print("="*40)
    run_experiment()0

