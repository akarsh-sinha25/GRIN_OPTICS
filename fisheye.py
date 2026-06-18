import numpy as np

def n(x,y,n0=2,a=100):
    r=np.sqrt(x*x+y*y)
    
    return (n0/(1+(r/a)**2))

def grad_n(x,y,n0=2,a=100):
    r=np.sqrt(x*x+y*y)
    
    factor=(-2*n0/(a*a*(1+(r/a)**2)**2))
    
    return np.array([factor*x,factor*y])

def deriv(state):
    x,y,px,py = state
    grad = grad_n(x, y)
    return np.array([px,py,grad[0],grad[1]])

from integrators import rk4
import matplotlib.pyplot as plt

angles=[-0.6,-0.55,-0.5,-0.45,-0.4,-0.2,0,0.2,0.4,0.45,0.5,0.55,0.6]

for theta in angles:
    state=np.array([-80,0, np.cos(theta), np.sin(theta)])

    positions=[]
    L_values=[]
    for i in range(500):

        positions.append(state.copy())
        L = (state[0]*state[3] - state[1]*state[2])
        L_values.append(L)
        
        state=rk4(state,deriv,0.5)
        
    positions=np.array(positions)
    
    plt.plot(positions[:,0],positions[:,1])
    
plt.axis("equal")
plt.show()            # graph matches with the fisheye lens diagram

#Second Figure

plt.figure()
plt.plot(L_values)
plt.title("Bouguer invariant") # this is nearly constant with only a small variation
plt.show()