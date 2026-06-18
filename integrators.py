def euler(state,deriv_fn,dt):
    return(state+dt*deriv_fn(state))

def rk4(state, deriv_fn,dt):
    k1=deriv_fn(state)
    k2=deriv_fn(state+dt*k1/2)
    k3=deriv_fn(state+dt*k2/2)
    k4=deriv_fn(state+dt*k3)
    
    return(state+dt*(k1+2*k2+2*k3+k4)/6)

#rk2 method (one method by my own)

def rk2(state, deriv_fn,dt):
    k1=deriv_fn(state)
    k2=deriv_fn(state+dt*k1/2)
    
    return (state+dt*k2)
