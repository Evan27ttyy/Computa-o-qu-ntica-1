from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator

# Criar circuito Bell State (emaranhamento quântico)
qc = QuantumCircuit(2, 2)
qc.h(0)           # Hadamard no qubit 0
qc.cx(0, 1)       # CNOT (emaranhamento)
qc.measure_all()  # Medir

# Mostrar circuito
print("🔬 Circuito Quântico:")
print(qc.draw())

# Simular
simulator = AerSimulator()
job = simulator.run(qc, shots=1000)
result = job.result()
counts = result.get_counts()

print(f"\n📊 Resultado (1000 execuções):")
print(f"   {counts}")

# Calcular probabilidades
total = sum(counts.values())
print(f"\n📈 Probabilidades:")
for state, count in counts.items():
    print(f"   |{state}⟩: {count/total*100:.1f}%")
