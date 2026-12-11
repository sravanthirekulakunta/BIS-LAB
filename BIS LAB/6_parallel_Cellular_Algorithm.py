
import numpy as np
import matplotlib.pyplot as plt

# 1. Objective function
def fitness(x):
    return x**2 - 4*x + 4


# 2. Initialize parameters
ROWS = 10
COLS = 10
ITERATIONS = 100

LB = -10
UB = 10

# 3. Initialize population
grid = np.random.uniform(
    LB, UB, (ROWS, COLS)
)

# 4. Evaluate initial fitness
fitness_grid = fitness(grid)

# Store best solution
best_index = np.unravel_index(
    np.argmin(fitness_grid),
    fitness_grid.shape
)

best_solution = grid[best_index]
best_fitness = fitness(best_solution)

convergence = []

# 5. Main PCA loop
for iteration in range(ITERATIONS):

    # Store new states separately
    new_grid = grid.copy()

    # 6. Update all cells using their neighbours
    for i in range(ROWS):
        for j in range(COLS):

            # Identify 3x3 neighbourhood
            r1 = max(0, i - 1)
            r2 = min(ROWS, i + 2)

            c1 = max(0, j - 1)
            c2 = min(COLS, j + 2)

            neighborhood = grid[r1:r2, c1:c2]

            # Evaluate neighbourhood fitness
            neighbor_fitness = fitness(neighborhood)

            # Find neighbour with minimum fitness
            best_neighbor_index = np.unravel_index(
                np.argmin(neighbor_fitness),
                neighbor_fitness.shape
            )

            # Update cell state
            new_grid[i, j] = neighborhood[
                best_neighbor_index
            ]

    # 7. Update all cell states simultaneously
    grid = new_grid.copy()

    # 8. Evaluate fitness
    fitness_grid = fitness(grid)

    # 9. Find global best solution
    current_index = np.unravel_index(
        np.argmin(fitness_grid),
        fitness_grid.shape
    )

    current_best = grid[current_index]
    current_fitness = fitness(current_best)

    if current_fitness < best_fitness:
        best_solution = current_best
        best_fitness = current_fitness

    convergence.append(best_fitness)

# 10. Display result
print("USN:1BF24CS250")
print("Best Solution:", best_solution)
print("Minimum Fitness:", best_fitness)

# 11. Plot convergence
plt.plot(convergence)
plt.xlabel("Iterations")
plt.ylabel("Best Fitness")
plt.title("Parallel Cellular Algorithm Convergence")
plt.show()
