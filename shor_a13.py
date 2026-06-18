from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister, transpile
from qiskit_aer import AerSimulator
from qiskit.circuit.library import QFT
from math import gcd
from fractions import Fraction

qr1 = QuantumRegister(4, 'x')
qr2 = QuantumRegister(4, 'f')
cr  = ClassicalRegister(4, 'c')
qc  = QuantumCircuit(qr1, qr2, cr)

qc.h(qr1)
qc.x(qr2[0])

qc.cswap(qr1[0], qr2[2], qr2[3])
qc.cswap(qr1[0], qr2[1], qr2[2])
qc.cswap(qr1[0], qr2[0], qr2[1])
for i in range(4):
    qc.cx(qr1[0], qr2[i])

qc.cswap(qr1[1], qr2[1], qr2[3])
qc.cswap(qr1[1], qr2[0], qr2[2])

qc.append(QFT(num_qubits=4, inverse=True), qr1)
qc.measure(qr1, cr)

sim    = AerSimulator()
result = sim.run(transpile(qc, sim), shots=1024).result()
counts = result.get_counts()
print("Counts:", counts)

print("\nAnalysis:")
for bitstring, count in sorted(counts.items(), key=lambda x: -x[1]):
    measured = int(bitstring, 2)
    if measured == 0:
        continue
    r = Fraction(measured / 16).limit_denominator(15).denominator
    if r % 2 == 0:
        f1 = gcd(13**(r//2) - 1, 15)
        f2 = gcd(13**(r//2) + 1, 15)
        print(f"  measured={measured}, r={r} -> 15 = {f1} x {f2}")