from integrators import (euler, rk4,rk2)
from compare_utility import (print_results, plot_trajectories, get_compute_accuracy)

import matplotlib.pyplot as plt

results = print_results(euler,rk2,rk4,dt=2)

data=get_compute_accuracy(results)

print(data)

plot_trajectories(results)
plt.show()
