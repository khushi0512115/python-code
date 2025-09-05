# Importing necessary libraries
import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import binom

# Parameters for binomial distribution
n = 10  # Number of trials
p = 0.5  # Probability of success
size = 10000  # Number of simulations


# Generating the binomial distribution manually
def binomial_distribution(n, p, size=1000):
    """Generate a binomial distribution using the formula"""
    # List to store binomial outcomes
    outcomes = []

    for _ in range(size):
        # Simulate n trials, where success is 1, failure is 0
        trials = np.random.binomial(1, p, n)  # 1 for success, 0 for failure
        outcomes.append(np.sum(trials))  # Count the number of successes

    return np.array(outcomes)


# Generate the binomial distribution
data = binomial_distribution(n, p, size=size)

# Plot the histogram of the binomial distribution
plt.hist(data, bins=np.arange(0, n + 1) - 0.5, density=True, alpha=0.6, color='g', edgecolor='black',
         label='Simulated Data')

# (Optional) Compare with the theoretical distribution using scipy.stats
x = np.arange(0, n + 1)
pmf = binom.pmf(x, n, p)
plt.plot(x, pmf, 'bo', ms=8, label='Theoretical PMF')

# Add titles and labels
plt.title(f'Binomial Distribution (n={n}, p={p})')
plt.xlabel('Number of Successes')
plt.ylabel('Probability')
plt.xticks(np.arange(0, n + 1))
plt.grid(True)
plt.legend()
plt.show()
