import numpy as np

matriz_manha=np.array([

    [10, 20, 10],
    [20, 30, 50],
    [100, 200, 30]

])

matriz_tarde=np.array([

    [40, 30, 0],
    [50, 0, 0],
    [200, 0, 0]

])

soma= matriz_manha + matriz_tarde

print(soma)

