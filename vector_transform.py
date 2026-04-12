import random
import numpy as np

# Initial vector
initial_vector = np.array([1, 4, 2, 8, 5, 7], dtype=float)

# Possible k values (excluding 0)
k_values = [-3, -2, -1, 1, 2, 3]

# Store results of each iteration
results = []

# 400 iterations - each using the original vector
for iteration in range(400):
    # Randomly select k
    k = random.choice(k_values)
    
    # Transform the original vector: new_value[i] = value[i] + k*i
    transformed_vector = np.array([initial_vector[i] + k * i for i in range(len(initial_vector))])
    
    # Store iteration result
    results.append({
        'iteration': iteration + 1,
        'k': k,
        'vector': transformed_vector.copy()
    })

# Print all 400 iterations
for result in results:
    print(f"Iteration {result['iteration']} (k={result['k']:2d}): {result['vector']}")
