import numpy as np
import matplotlib.pyplot as plt

# Parameters for the binomial distribution
n = 10  # number of trials
p = 0.5  # probability of success in a single trial
size = 1000  # number of experiments (samples)

# Generate random samples following a binomial distribution
samples = np.random.binomial(n, p, size)

# Plotting the histogram of the samples
plt.hist(samples, bins=np.arange(n+2)-0.5, edgecolor='black', density=True)
plt.title('Binomial Distribution (n=10, p=0.5)')
plt.xlabel('Number of successes')
plt.ylabel('Probability')
plt.grid(True)
plt.show()
