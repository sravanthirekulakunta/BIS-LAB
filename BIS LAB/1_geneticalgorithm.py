
import random

# Objective function
def fitness(x):
    return x ** 2

# Convert binary chromosome to decimal
def decode(chromosome):
    return int(chromosome, 2)

# Initialize parameters
POP_SIZE = 6
CHROMOSOME_LENGTH = 5
GENERATIONS = 20
PC = 0.8          # Crossover probability
PM = 0.1          # Mutation probability

# 1. Initialize random population
population = []

for i in range(POP_SIZE):
    chromosome = ''.join(
        random.choice('01')
        for _ in range(CHROMOSOME_LENGTH)
    )
    population.append(chromosome)

best_chromosome = None
best_fitness = float('-inf')

# 2. Repeat for each generation
for generation in range(GENERATIONS):

    # 3. Fitness evaluation
    fitness_values = [
        fitness(decode(ch))
        for ch in population
    ]

    # Update best solution found so far
    for i in range(POP_SIZE):
        if fitness_values[i] > best_fitness:
            best_fitness = fitness_values[i]
            best_chromosome = population[i]

    # 4. Roulette Wheel Selection
    total_fitness = sum(fitness_values)

    probabilities = [
        f / total_fitness for f in fitness_values
    ]

    new_population = []

    while len(new_population) < POP_SIZE:

        parents = random.choices(
            population,
            weights=probabilities,
            k=2
        )

        parent1, parent2 = parents

        # 5. Single-point crossover
        if random.random() < PC:

            point = random.randint(
                1, CHROMOSOME_LENGTH - 1
            )

            child1 = (
                parent1[:point] + parent2[point:]
            )

            child2 = (
                parent2[:point] + parent1[point:]
            )

        else:
            child1 = parent1
            child2 = parent2

        # 6. Bit flip mutation
        def mutate(child):
            genes = list(child)

            for i in range(CHROMOSOME_LENGTH):
                if random.random() < PM:
                    genes[i] = (
                        '1' if genes[i] == '0' else '0'
                    )

            return ''.join(genes)

        child1 = mutate(child1)
        child2 = mutate(child2)

        new_population.append(child1)

        if len(new_population) < POP_SIZE:
            new_population.append(child2)

    # 7. Replace old population
    population = new_population

# 8. Final output
print("USN:1BF24CS250")
print("   ")
print("Best Chromosome:", best_chromosome)

best_x = decode(best_chromosome)


print("Best Solution (x):", best_x)
print("Maximum Fitness:", best_fitness)
