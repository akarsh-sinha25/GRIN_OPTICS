#testing to use matplotlib
import numpy as np 
state = np.array([0,0,1,0])
print(state)

def deriv(state):
    x,y,px,py=state
    
    dx=px
    dy=py
    
    dpx=0
    dpy=0.01
    
    return np.array([dx,dy,dpx,dpy])

def euler(state,deriv,dt):
    return(state+dt*deriv(state))

positions=[]

for i in range(300):
    positions.append(state.copy())
    state = euler(state,deriv,0.1)
    
import matplotlib.pyplot as plt 

positions=np.array(positions)

plt.plot(positions[:,0], positions[:,1])

plt.show()
