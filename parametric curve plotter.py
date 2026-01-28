import matplotlib.pyplot as plt
import numpy as np
import math
t = np.arange(0, 200*math.pi, 0.01)
r = math.sqrt(0.5)
plt.plot(     (1-r)*np.cos(t)  +  r * np.cos( ( (1-r)/r) * t )   ,    (1-r)*np.sin(t)  -  r * np.sin( ( (1-r)/r) * t )  )
plt.show()