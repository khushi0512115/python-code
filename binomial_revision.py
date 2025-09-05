'''import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import binom

# Observed data
observed_values = np.array([0, 1, 2, 3, 4, 5])  # Correct length
frequencies = np.array([5,20,40,25,8,2])  # Correct length
total_observations = sum(frequencies)

# Number of trials (n) and probability of success (p) in the binomial distribution
n = max(observed_values)
p = np.sum(observed_values*frequencies)/total_observations

# Calculate the mean and standard deviation for the binomial distribution
#mu = n * p
#sigma = np.sqrt(n * p * (1 - p))

# Calculate theoretical probabilities using the binomial PMF
theoretical_probs = binom.pmf(observed_values, n, p)

# Calculate theoretical frequencies
theoretical_frequencies = theoretical_probs * total_observations

# Display results
print(f"Estimated parameters : n={n},p={p: .4f}")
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
plt.title("Comparison of Observed and Theoretical Frequencies (Binomial Distribution)")
plt.legend()
plt.grid(alpha=1.0)

# Show the plot
plt.show()'''

import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import binom

# Observed data
observed_values = np.array([0, 1, 2, 3, 4, 5])  # Correct length
frequencies = np.array([5, 20, 40, 25, 8, 2])  # Correct length
total_observations = sum(frequencies)


n = max(observed_values)
p = np.sum(observed_values * frequencies) / (total_observations * n)  # Estimating p from observed data

# Calculate theoretical probabilities using the binomial PMF
theoretical_probs = binom.pmf(observed_values, n, p)

# Calculate theoretical frequencies
theoretical_frequencies = theoretical_probs * total_observations

# Display results
print(f"Estimated parameters: n={n}, p={p:.4f}")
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
plt.title("Comparison of Observed and Theoretical Frequencies (Binomial Distribution)")
plt.legend()
plt.grid(alpha=1.0)

# Show the plot
plt.show()
