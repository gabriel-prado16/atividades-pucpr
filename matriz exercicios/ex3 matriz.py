import numpy as np

ingredientes = np.array ([

    [4, 5, 10],
    [5, 5, 7]

])

lanches = np.array ([

    [5, 10],
    [20, 4],
    [10, 0]

])

soma = lanches @ ingredientes

print(f"{soma}")