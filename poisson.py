'''import numpy as np
import matplotlib.pyplot as plt

# Parameters for the Poisson distribution
lambda_ = 5  # average rate (mean number of occurrences)
size = 1000  # number of samples to generate

# Generate random samples following a Poisson distribution
samples = np.random.poisson(lambda_, size)

# Plotting the histogram of the samples
plt.hist(samples, bins=range(min(samples), max(samples) + 1), edgecolor='black', density=True)
plt.title(f'Poisson Distribution (λ={lambda_})')
plt.xlabel('Number of occurrences')
plt.ylabel('Probability')
plt.grid(True)
plt.show()'''
'''# Import necessary libraries
import numpy as np
import matplotlib.pyplot as plt
from scipy.special import factorial  # Import factorial from scipy.special

# Parameters for Poisson distribution
lambda_poisson = 5  # Average rate of events (lambda)
size = 10000        # Number of simulations

# Function to simulate Poisson distribution manually
def poisson_distribution(lambda_poisson, size=1000):
    """Generate a Poisson distribution using the formula"""
    # Generate random Poisson-distributed data
    data = np.random.poisson(lam=lambda_poisson, size=size)
    return data

# Generate the Poisson distribution
data = poisson_distribution(lambda_poisson, size=size)

# Plot the histogram of the Poisson distribution
plt.hist(data, bins=np.arange(0, np.max(data) + 1) - 0.5, density=True, alpha=0.6, color='b', edgecolor='black', label='Simulated Data')

# (Optional) Plot the theoretical Poisson distribution
# Define the x values (possible counts) and compute the PMF for Poisson
x = np.arange(0, np.max(data) + 1)
pmf = (lambda_poisson**x * np.exp(-lambda_poisson)) / factorial(x)  # Using scipy.special.factorial

# Plot theoretical PMF
plt.plot(x, pmf, 'ro', ms=8, label='Theoretical PMF')

# Add titles and labels
plt.title(f'Poisson Distribution (λ={lambda_poisson})')
plt.xlabel('Number of Events')
plt.ylabel('Probability')
plt.xticks(np.arange(0, np.max(data) + 1))
plt.grid(True)
plt.legend()
plt.show()'''
import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import poisson

# Observed data
observed_values = np.array([0, 1, 2, 3, 4, 5])  # Correct length
frequencies = np.array([5, 20, 40, 25, 8, 2])  # Correct length
total_observations = sum(frequencies)

# Estimate the parameter λ (mean of observed data)
lambda_estimate = np.sum(observed_values * frequencies) / total_observations  # λ estimate

# Calculate theoretical probabilities using the Poisson PMF
theoretical_probs = poisson.pmf(observed_values, lambda_estimate)

# Calculate theoretical frequencies
theoretical_frequencies = theoretical_probs * total_observations

# Display results
print(f"Estimated parameter: λ={lambda_estimate:.4f}")
print("\n values | observed frequency | theoretical frequency")
for values, observed, theoretical in zip(observed_values, frequencies, theoretical_frequencies):
    print(f"{values:6d} | {observed:18d} | {theoretical:21.4f}")

# Plotting the histograms
plt.figure(figsize=(8, 6))

# Histogram of observed data
plt.bar(observed_values - 0.1, frequencies, width=0.2, label="Observed frequencies", color='blue', align='center')

# Histogram of theoretical data
plt.bar(observed_values + 0.1, theoretical_frequencies, width=0.2, label="Theoretical frequencies", color='orange', align='center')

# Adding labels and titles
plt.xlabel("Observed values")
plt.ylabel("Frequency")
plt.title("Comparison of Observed and Theoretical Frequencies (Poisson Distribution)")
plt.legend()
plt.grid(alpha=1.0)

# Show the plot
plt.show()

