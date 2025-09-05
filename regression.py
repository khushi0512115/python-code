#fitting of linear regression line through given data set and testing of goodness of fit mean error

import numpy as np
import matplotlib.pyplot as plt

#data set

x=np.array([2,4,6,8,10])
y=np.array([5,7,9,8,11])

#compute slope(m) and intercept(c)

n=len(x)
m = (n*np.sum(x*y)-np.sum(x)*np.sum(y))/(n*np.sum(x**2)-(np.sum(x))**2)
c=(np.sum(y)-m*np.sum(x)/n)

#predicted values

y_pred = m*x+c

#compute error metrices

MAE=np.mean(np.abs(y-y_pred))
MSE=np.mean((y-y_pred)**2)
RMSE=np.sqrt(MSE)

#display results

print(f"Equation of regression line: y={m:.2f}x+{c:.2f}")
print(f"Mean Absolute Error(MAE):{MAE:.2f}")
print(f"Mean Squared Error(MSE):{MSE:.2f}")
print(f"Root Squared Mean Error(RMSE):{RMSE:.2f}")

#Plot the regression line

plt.scatter(x,y,color='red',label="Actual Data")
plt.plot(x,y_pred,color="blue",label="regression line")
plt.xlabel("x")
plt.ylabel("y")
plt.title("Linear Regression Fit")
plt.legend()
plt.show()