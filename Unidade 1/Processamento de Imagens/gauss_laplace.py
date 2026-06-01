from aux_filtro import (
    normaliza_filtro,
    aplica_filtro
)
def filtro_gaussiano_laplaciano(matriz, tolerancia=2.0):
    """
    Filtro Gaussiano (suavização) seguido de Laplaciano (detecção de bordas).
    Retorna matriz binária: 255 = borda, 0 = fundo.
    """
    gauss = normaliza_filtro([
        [1, 2, 1],
        [2, 4, 2],
        [1, 2, 1]
    ])
    laplace = [
        [0,  1, 0],
        [1, -4, 1],
        [0,  1, 0]
    ]
    suavizada = aplica_filtro(matriz, gauss)
    lap = aplica_filtro(suavizada, laplace)
    resultado = [[255 if abs(lap[i][j]) > tolerancia else 0
                  for j in range(len(lap[0]))]
                 for i in range(len(lap))]
    return resultado

