
import numpy as np
import math

# 1. Objective function
def fitness(x):
    return x ** 2


# 2. Generate Levy flight using Mantegna's method
def levy_flight():

    beta = 1.5

    sigma = (
        math.gamma(1 + beta)
        * math.sin(math.pi * beta / 2)
        /
        (
            math.gamma((1 + beta) / 2)
            * beta
            * 2 ** ((beta - 1) / 2)
        )
    ) ** (1 / beta)

    u = np.random.normal(0, sigma)
    v = np.random.normal(0, 1)

    step = u / (abs(v) ** (1 / beta))

    return step


# 3. Initialize parameters
N = 10
PA = 0.25
ALPHA = 0.01
ITERATIONS = 100

LB = -5
UB = 5

# 4. Initialize host nests
nests = np.random.uniform(LB, UB, N)

# Evaluate initial fitness
fitness_values = np.array([
    fitness(x) for x in nests
])

# Store best solution
best_index = np.argmin(fitness_values)

best_solution = nests[best_index]
best_fitness = fitness_values[best_index]

# Store convergence values
convergence = []

# 5. Main algorithm
for t in range(ITERATIONS):

    # 6. Generate new cuckoo solution
    for i in range(N):

        step = levy_flight()

        new_solution = (
            nests[i] + ALPHA * step
        )

        new_solution = np.clip(
            new_solution, LB, UB
        )

        new_fitness = fitness(new_solution)

        # 7. Select a random host nest
        j = np.random.randint(N)

        # 8. Compare fitness and replace
        if new_fitness < fitness_values[j]:

            nests[j] = new_solution
            fitness_values[j] = new_fitness

    # 9. Abandon worst nests
    abandon_count = max(1, int(PA * N))

    worst_indices = np.argsort(
        fitness_values
    )[::-1]

    for j in worst_indices[:abandon_count]:

        nests[j] = np.random.uniform(LB, UB)

        fitness_values[j] = fitness(nests[j])

    # 10. Preserve and update best solution
    current_index = np.argmin(fitness_values)

    if fitness_values[current_index] < best_fitness:

        best_solution = nests[current_index]
        best_fitness = fitness_values[current_index]

    convergence.append(best_fitness)

# 11. Final output
print("USN:1BF24CS250")
print("Best Solution:", best_solution)
print("Minimum Fitness:", best_fitness)

# 12. Display convergence
import matplotlib.pyplot as plt

plt.plot(convergence)
plt.xlabel("Iterations")
plt.ylabel("Best Fitness")
plt.title("Cuckoo Search Convergence")
plt.show()
