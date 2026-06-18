import numpy as np

def n(x,y):
    r=np.sqrt(x*x+y*y)
    
    return np.sqrt(2-(r/100)**2)

def grad_n(x,y):
    r=np.sqrt(x*x+y*y)
    
    nr=n(x,y)
    
    return np.array([-x/(100*100*nr),-y/(100*100*nr)])

def deriv(state):
    x,y,px,py = state
    grad = grad_n(x, y)
    return np.array([px,py,grad[0],grad[1]])

from integrators import rk4
import matplotlib.pyplot as plt

starts = [-60,40,-20,0,20,40,60]
for y0 in starts:
    state=np.array([-120,y0,1,0])

    positions=[]
    L_values=[]
    for i in range(250):

        positions.append(state.copy())
        L = (state[0]*state[3] - state[1]*state[2])
        L_values.append(L)
        
        state=rk4(state,deriv,0.5)
        
    positions=np.array(positions)
    
    plt.plot(positions[:,0],positions[:,1])
    
plt.axis("equal")
plt.show()            # graph matches with the lubenberg lens diagram, but not entirely

#Second Figure

plt.figure()
plt.plot(L_values)
plt.title("Bouguer invariant") # this is exactly constant
plt.show()