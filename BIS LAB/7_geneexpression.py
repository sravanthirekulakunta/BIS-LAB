
import random

# Objective function
def fitness(x):
    return x ** 2

# 1. Gene Expression
def gene_expression(chromosome):
    return int(chromosome, 2)

# 2. Initialize parameters
POP_SIZE = 6
GENE_LENGTH = 5
GENERATIONS = 20
PC = 0.8
PM = 0.1

# 3. Initialize random population
population = []

for i in range(POP_SIZE):
    chromosome = ''.join(
        random.choice('01')
        for _ in range(GENE_LENGTH)
    )
    population.append(chromosome)

best_chromosome = None
best_fitness = float('-inf')
best_solution = None

# 4. Repeat for each generation
for generation in range(GENERATIONS):

    # 5. Gene Expression
    expressed = [
        gene_expression(ch)
        for ch in population
    ]

    # 6. Fitness Evaluation
    fitness_values = [
        fitness(x) for x in expressed
    ]

    # Store best solution
    for i in range(POP_SIZE):
        if fitness_values[i] > best_fitness:
            best_fitness = fitness_values[i]
            best_chromosome = population[i]
            best_solution = expressed[i]

    # 7. Selection - Roulette Wheel
    total_fitness = sum(fitness_values)

    if total_fitness == 0:
        probabilities = [1 / POP_SIZE] * POP_SIZE
    else:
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

        # 8. Crossover
        if random.random() < PC:

            point = random.randint(1, GENE_LENGTH - 1)

            child1 = (
                parent1[:point] + parent2[point:]
            )

            child2 = (
                parent2[:point] + parent1[point:]
            )

        else:
            child1 = parent1
            child2 = parent2

        # 9. Mutation
        def mutate(chromosome):

            genes = list(chromosome)

            for i in range(GENE_LENGTH):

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

    # 10. Update population
    population = new_population

# Final gene expression and fitness evaluation
for chromosome in population:

    x = gene_expression(chromosome)
    f = fitness(x)

    if f > best_fitness:
        best_fitness = f
        best_chromosome = chromosome
        best_solution = x

# Display results
print("USN:1BF24CS250")
print("Best Genetic Sequence:", best_chromosome)
print("Expressed Solution:", best_solution)
print("Best Fitness:", best_fitness)
