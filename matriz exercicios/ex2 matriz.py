import numpy as np
estoque_inicial=np.array([
    [100, 100, 50],
    [100, 100, 200],
    [50, 50, 25]
])
estoque_vendas=np.array([
    [50, 87, 20],
    [50, 25, 189],
    [25, 20, 25]
])
resultado= estoque_inicial - estoque_vendas
print(f"O estoque é: {estoque_inicial} \n")
print(f"Foram vendidos: {estoque_vendas} \n")
print(f"após as vendas restam: {resultado}")