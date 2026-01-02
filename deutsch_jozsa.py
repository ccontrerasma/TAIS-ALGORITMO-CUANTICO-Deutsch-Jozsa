from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator
import numpy as np
import matplotlib.pyplot as plt

# --------------------------------------------------
#  Deutsch-Jozsa
# --------------------------------------------------
def dj_query(num_qubits):
    qc = QuantumCircuit(num_qubits + 1)

    # Con 50% de probabilidad, función constante
    if np.random.randint(0, 2):
        qc.x(num_qubits)

    if np.random.randint(0, 2):
        return qc

    # Si no, la función será balanceada
    on_states = np.random.choice(
        range(2**num_qubits),
        2**num_qubits // 2,
        replace=False,
    )

    def add_x_gates(qc, bit_string):
        for qubit, bit in enumerate(reversed(bit_string)):
            if bit == "1":
                qc.x(qubit)

    for state in on_states:
        qc.barrier()
        add_x_gates(qc, f"{state:0{num_qubits}b}")
        qc.mcx(list(range(num_qubits)), num_qubits)
        add_x_gates(qc, f"{state:0{num_qubits}b}")

    qc.barrier()
    return qc


# --------------------------------------------------
# Compilar el circuito Deutsch-Jozsa
# --------------------------------------------------
def compile_circuit(function: QuantumCircuit):
    n = function.num_qubits - 1
    qc = QuantumCircuit(n + 1, n)

    qc.x(n)
    qc.h(range(n + 1))
    qc.compose(function, inplace=True)
    qc.h(range(n))
    qc.measure(range(n), range(n))

    return qc


# --------------------------------------------------
# Ejecutar el algoritmo Deutsch-Jozsa
# --------------------------------------------------
def dj_algorithm(function: QuantumCircuit):
    qc = compile_circuit(function)

    simulator = AerSimulator()
    result = simulator.run(qc, shots=1, memory=True).result()
    measurement = result.get_memory()[0]

    if "1" in measurement:
        return "balanced", qc
    return "constant", qc


# --------------------------------------------------
# EJECUCIÓN FINAL
# --------------------------------------------------
if __name__ == "__main__":
    num_qubits = 3

    oracle = dj_query(num_qubits)
    result, circuit = dj_algorithm(oracle)

    print("Resultado del algoritmo Deutsch-Jozsa:")
    print(result)

    # Mostrar el circuito en gráfico
    circuit.draw("mpl")
    plt.show()
