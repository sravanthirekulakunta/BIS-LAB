
import numpy as np
import matplotlib.pyplot as plt

# 1. Objective function
def fitness(x):
    return np.sum(x ** 2)


# 2. Initialize parameters
N = 10
DIM = 2
ITERATIONS = 100

LB = -5
UB = 5

# 3. Initialize wolf population
wolves = np.random.uniform(
    LB, UB, (N, DIM)
)

# Initialize alpha, beta and delta
alpha = np.zeros(DIM)
beta = np.zeros(DIM)
delta = np.zeros(DIM)

alpha_score = float('inf')
beta_score = float('inf')
delta_score = float('inf')

convergence = []

# 4. Main GWO loop
for t in range(ITERATIONS):

    # 5. Fitness evaluation
    for i in range(N):

        wolves[i] = np.clip(wolves[i], LB, UB)

        score = fitness(wolves[i])

        # 6. Update alpha, beta and delta
        if score < alpha_score:

            delta_score = beta_score
            delta = beta.copy()

            beta_score = alpha_score
            beta = alpha.copy()

            alpha_score = score
            alpha = wolves[i].copy()

        elif score < beta_score:

            delta_score = beta_score
            delta = beta.copy()

            beta_score = score
            beta = wolves[i].copy()

        elif score < delta_score:

            delta_score = score
            delta = wolves[i].copy()

    # 7. Decrease parameter a from 2 to 0
    a = 2 - 2 * t / ITERATIONS

    # 8. Update positions of wolves
    for i in range(N):

        # Alpha position update
        r1 = np.random.rand(DIM)
        r2 = np.random.rand(DIM)

        A1 = 2 * a * r1 - a
        C1 = 2 * r2

        D_alpha = np.abs(C1 * alpha - wolves[i])
        X1 = alpha - A1 * D_alpha

        # Beta position update
        r1 = np.random.rand(DIM)
        r2 = np.random.rand(DIM)

        A2 = 2 * a * r1 - a
        C2 = 2 * r2

        D_beta = np.abs(C2 * beta - wolves[i])
        X2 = beta - A2 * D_beta

        # Delta position update
        r1 = np.random.rand(DIM)
        r2 = np.random.rand(DIM)

        A3 = 2 * a * r1 - a
        C3 = 2 * r2

        D_delta = np.abs(C3 * delta - wolves[i])
        X3 = delta - A3 * D_delta

        # Final position update
        wolves[i] = (X1 + X2 + X3) / 3

        # 9. Boundary handling
        wolves[i] = np.clip(wolves[i], LB, UB)

    # Store best fitness
    convergence.append(alpha_score)

# 10. Final output
print("USN:1BF24CS250")
print("Alpha Wolf Position:", alpha)
print("Minimum Fitness:", alpha_score)

# 11. Plot convergence curve
plt.plot(convergence)
plt.xlabel("Iterations")
plt.ylabel("Best Fitness")
plt.title("GWO Convergence Curve")
plt.show()
