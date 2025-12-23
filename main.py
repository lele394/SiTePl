# import SiTePl as spl
# import math as m
# import numpy as np


# x = [m.sin(i/10) for i in range(100)]
# y = [i for i in x]



# graph = spl.Graph()

# graph.plot(x, y, color=spl.Color.GREEN)
# graph.show()
# input()




import SiTePl as spl
import numpy as np

# data = np.random.rand(10,10)
# 2D sinwave pattern
x = np.linspace(0, 4 * np.pi, 40)
y = np.linspace(0, 4 * np.pi, 40)
X, Y = np.meshgrid(x, y)
data = (np.sin(X) + np.cos(Y)) 


hm = spl.Heatmap(data, cmap='test', colorbar=True,
                 x_label=["A","B","C"], y_label=["top","1/3rd","2/3rd", "bottom"],
                 title="My heatmap", scale=2, gap=4)
hm.show()


spl.cmap.print_all()
