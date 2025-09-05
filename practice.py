import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import norm

#observed data
observed_values= np.array([1,2,3,4,5,6,7,8,9,10,11,12])
frequencies = np.array([0,10,15,25,40,44,41,22,15,15,5,1])
total_observations = sum(frequencies)
#calculate mean and standard deviation
mu=np.sum(observed_values*frequencies)/total_observations
sigma=np.sqrt(np.sum(frequencies*(observed_values- mu)**2)/total_observations)
#calculate theoretical probabilities
theoretical_probs = norm.pdf(observed_values,mu,sigma)
#calculate theoretical frequencies
theoretical_frequencies=theoretical_probs*total_observations
#display results
print({"observed mean(mu),{mu:4f},standard deviation(sigma},{sigma:4f}"})
print("\n values| observed frequency | theoretical frequency")
for values ,observed,theoretical in zip(observed_values,frequencies,theoretical_frequencies):
    print(f"{values:6d}|{observed:18d}|{theoretical:21.4f}")
    #plotting the histograms
    plt.figure(figsize=(8,6))
    #histogram of observed data
    plt.bar(observed_values-0.1,frequencies,width=0.2,label="observed frequencies",color='blue',align='center')
    #histogram of theoretical dats
    plt.bar(observed_values + 0.1,theoretical_frequencies,width=0.2,label="theoretical frequencies",color='orange',align='center')
    #adding labels and titles
    plt.xlabel("observed values")
    plt.ylabel("frequency")
    plt.title("comparison of observed and theoretical frequencies")
    plt.legend()
    plt.grid(alpha=1.0)

    #show the plot
    plt.show()










