import math
from aux_filtro import (
    normaliza_filtro,
    aplica_filtro
)

def filtro_gaussiano_sobel(matriz, threshold=20.0):
    """
    Filtro Gaussiano (suavização) + Sobel (gradiente de bordas).
    Retorna matriz binária: 1 = borda, 0 = fundo.
    """
    gauss = normaliza_filtro([
        [1, 2, 1],
        [2, 4, 2],
        [1, 2, 1]
    ])
    sobel_x = [
        [-1, 0, 1],
        [-2, 0, 2],
        [-1, 0, 1]
    ]
    sobel_y = [
        [-1, -2, -1],
        [ 0,  0,  0],
        [ 1,  2,  1]
    ]
    suavizada = aplica_filtro(matriz, gauss)
    gx = aplica_filtro(suavizada, sobel_x)
    gy = aplica_filtro(suavizada, sobel_y)
    linhas = len(gx)
    colunas = len(gx[0])
    magnitude = [[math.sqrt(gx[i][j]**2 + gy[i][j]**2)
                  for j in range(colunas)]
                 for i in range(linhas)]
    resultado = [[1 if magnitude[i][j] > threshold else 0
                  for j in range(colunas)]
                 for i in range(linhas)]
    return resultado