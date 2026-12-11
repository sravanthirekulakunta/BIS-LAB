
import numpy as np

# 1. Objective function
def fitness(position):
    return position[0]**2 + position[1]**2


# 2. Initialize parameters
N = 5
ITERATIONS = 100

W = 0.3
C1 = 2
C2 = 2

DIM = 2
LOWER = -5
UPPER = 5

# 3. Initialize particle positions and velocities
positions = np.random.uniform(
    LOWER, UPPER, (N, DIM)
)

velocities = np.zeros((N, DIM))

# Initialize personal best
pbest = positions.copy()

pbest_fitness = np.array([
    fitness(p) for p in positions
])

# 4. Find global best
best_index = np.argmin(pbest_fitness)

gbest = pbest[best_index].copy()
gbest_fitness = pbest_fitness[best_index]

# 5. Repeat for maximum iterations
for t in range(ITERATIONS):

    for i in range(N):

        # 6. Generate random numbers
        r1 = np.random.rand(DIM)
        r2 = np.random.rand(DIM)

        # 7. Update velocity
        velocities[i] = (
            W * velocities[i]
            + C1 * r1 * (pbest[i] - positions[i])
            + C2 * r2 * (gbest - positions[i])
        )

        # 8. Update position
        positions[i] = positions[i] + velocities[i]

        # Keep particles within search limits
        positions[i] = np.clip(
            positions[i], LOWER, UPPER
        )

        # 9. Evaluate fitness
        current_fitness = fitness(positions[i])

        # 10. Update personal best
        if current_fitness < pbest_fitness[i]:

            pbest[i] = positions[i].copy()
            pbest_fitness[i] = current_fitness

        # 11. Update global best
        if pbest_fitness[i] < gbest_fitness:

            gbest = pbest[i].copy()
            gbest_fitness = pbest_fitness[i]

# 12. Display result
print("USN:1BF24CS250")
print("Global Best Position:", gbest)
print("Minimum Fitness:", gbest_fitness)
