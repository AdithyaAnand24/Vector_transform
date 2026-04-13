import random
import numpy as np
import pandas as pd

# Initial vector
initial_vector = np.array([1, 4, 2, 8, 5, 7], dtype=int)

def save_csv(results, filename='simulation_results.csv'):
    """Save simulation results to a CSV file."""
    data_list = []
    for result in results:
        row = {
            'iteration': f"Iteration {result['iteration']}.",
            'vector': str([int(x) for x in result['vector']])
        }
        data_list.append(row)
    
    df = pd.DataFrame(data_list)
    df.to_csv(filename, index=False, sep='\t', quoting=None)
    print(f"Data saved to {filename}")

# Possible k values (excluding 0)
k_values = [-2, -1, 0, 1, 2]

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
        'vector': transformed_vector.copy()
    })

# Print all 400 iterations
for result in results:
    print(f"Iteration {result['iteration']}. {[int(x) for x in result['vector']]}")

# Save the results
save_csv(results)
