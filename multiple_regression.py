import numpy as np 
from scipy.linalg import solve 
#data set 
x1=np.array([2,4,6,8,11]) 
x2=np.array([1,2,3,4,6])
y=np.array([5,7,9,8,12])
n=len(y)    
#compute summations 
x1_sum=np.sum(x1)
x2_sum=np.sum(x2)
y_sum=np.sum(y)
x1y_sum=np.sum(x1*y)
x2y_sum=np.sum(x2*y) 
x1x1_sum=np.sum(x1*x1)
x2x2_sum=np.sum(x2*x2)
x1x2_sum=np.sum(x1*x2)     

#construct matrix 
A=np.array([[n,x1_sum,x2_sum],[x1_sum,x1x1_sum,x1x2_sum],[x2_sum,x1x2_sum,x2x2_sum]])
B=np.array([y_sum,x1y_sum,x2y_sum])  
#solve the data values  
beta=solve(A,B)
#solve coefficients
beta_0,beta_1,beta_2=beta    
#compute predict values 
y_pred=beta_0+beta_1*x1+beta_2*x2     
#compute error
MAE = np.mean(np.abs(y-y_pred))
MSE = np.mean((y-y_pred)**2)   
RMSE= np.sqrt(MSE)
#print results
print(f"EQUATION OF REGRESSION PLANE:Y={beta_1:.4f}x1+{beta_2:.4f}x2+{beta_0:.4f}")
print(f"mean absolute errors(MAE):{MAE:.2f}")
print(f"mean square error(MSE):{MSE:.2f}")  
print(f"root mean square error(RMSE):{RMSE:.2f}")