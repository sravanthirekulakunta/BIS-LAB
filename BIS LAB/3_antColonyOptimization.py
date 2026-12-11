
import random

# 1. Distance matrix
distance = [
    [0,  2,  9, 10,  7],
    [2,  0,  6,  4,  3],
    [9,  6,  0,  8,  5],
    [10, 4,  8,  0,  6],
    [7,  3,  5,  6,  0]
]

# 2. Initialize parameters
n = len(distance)
ants = 5
iterations = 100

alpha = 1       # Pheromone importance
beta = 2        # Distance importance
rho = 0.5       # Evaporation rate
Q = 100         # Pheromone constant

# 3. Initialize pheromone
pheromone = [
    [1.0 for j in range(n)]
    for i in range(n)
]

# 4. Heuristic information
heuristic = [
    [
        1 / distance[i][j] if i != j else 0
        for j in range(n)
    ]
    for i in range(n)
]

best_tour = None
best_distance = float('inf')

# 5. Repeat for each iteration
for iteration in range(iterations):

    all_tours = []
    all_lengths = []

    # 6. Each ant constructs a tour
    for ant in range(ants):

        start = random.randrange(n)

        tour = [start]
        unvisited = list(range(n))
        unvisited.remove(start)

        # Select next city until all cities are visited
        while unvisited:

            current = tour[-1]

            # Calculate selection probabilities
            weights = []

            for city in unvisited:

                weight = (
                    pheromone[current][city] ** alpha
                    * heuristic[current][city] ** beta
                )

                weights.append(weight)

            # Normalize probabilities
            total = sum(weights)

            probabilities = [
                w / total for w in weights
            ]

            # Roulette wheel selection
            next_city = random.choices(
                unvisited,
                weights=probabilities,
                k=1
            )[0]

            tour.append(next_city)
            unvisited.remove(next_city)

        # Return to starting city
        tour.append(start)

        # 7. Calculate total tour distance
        total_distance = 0

        for i in range(len(tour) - 1):

            total_distance += distance[
                tour[i]
            ][
                tour[i + 1]
            ]

        all_tours.append(tour)
        all_lengths.append(total_distance)

        # Update best tour
        if total_distance < best_distance:

            best_distance = total_distance
            best_tour = tour.copy()

    # 8. Pheromone evaporation
    for i in range(n):
        for j in range(n):

            pheromone[i][j] *= (1 - rho)

    # 9. Pheromone deposition
    for ant in range(ants):

        tour = all_tours[ant]
        length = all_lengths[ant]

        deposit = Q / length

        for i in range(len(tour) - 1):

            a = tour[i]
            b = tour[i + 1]

            pheromone[a][b] += deposit
            pheromone[b][a] += deposit

# 10. Display best result
city_names = ['A', 'B', 'C', 'D', 'E']

best_route = [
    city_names[i] for i in best_tour
]

print("USN:1BF24CS250")
print("Best Tour:", " -> ".join(best_route))
print("Minimum Distance:", best_distance)
