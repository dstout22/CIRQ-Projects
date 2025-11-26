#TO REACTIVATE CIRQ: source ~/cirq-env/bin/activate
#TO DEACTIVATE CIRQ: deactivate

import cirq
import cirq_google
import random

a = cirq.NamedQubit("a")
b = cirq.NamedQubit("b")
c = cirq.NamedQubit("c")

#prepares |GHZ> [(1/sqrt(2))(|000> + |111>)]
ops = [cirq.H(a), cirq.CNOT(a,b), cirq.CNOT(b,c)]

#applies a random gate (X, Y, Z) to the first qubit
randomGate = random.randint(1,3)

if randomGate == 1:
    ops.append((cirq.X ** 0.5)(a))
elif randomGate == 2:
    ops.append((cirq.Y ** 0.5)(a))
elif randomGate == 3:
    ops.append((cirq.Z ** 0.5)(a))

#stores each resulting state as an array 
ops.append(cirq.measure(a, b, c, key="m"))

#runs 2000 simulations - captures results in "measurements"
circuit = cirq.Circuit(ops)
simulator = cirq.Simulator()
result = simulator.run(circuit, repetitions=2000)
measurements = result.measurements["m"]

#creates a matrix with each of the 3-qubit entangled states
#each index corresponds to the occurences of each state
resultingStates = [0] * 8
for arr in measurements:
    value = 0
    for index, num in enumerate(arr):
        if num == 1:
            value += 2 ** (2 - index)
    resultingStates[value] += 1

#prints the number of occurences of each state
#results printed in binary order
print("\nresults of |000> - " + str(resultingStates[0]))
print("results of |001> - " + str(resultingStates[1]))
print("results of |010> - " + str(resultingStates[2]))
print("results of |011> - " + str(resultingStates[3]))
print("results of |100> - " + str(resultingStates[4]))
print("results of |101> - " + str(resultingStates[5]))
print("results of |110> - " + str(resultingStates[6]))
print("results of |111> - " + str(resultingStates[7]))