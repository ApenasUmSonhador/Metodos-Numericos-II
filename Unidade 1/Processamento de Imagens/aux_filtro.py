def normaliza_filtro(filtro):
    """Normaliza filtro 3x3 para soma = 1."""
    soma = sum(filtro[i][j] for i in range(3) for j in range(3))
    if soma == 0:
        return filtro
    return [[filtro[i][j] / soma for j in range(3)] for i in range(3)]


def aplica_filtro(entrada, filtro):
    """
    Convolução 2D 'valid' (sem padding): saída tem
    (linhas-2) x (colunas-2) elementos.
    """
    linhas = len(entrada)
    colunas = len(entrada[0])
    saida = [[0.0] * (colunas - 2) for _ in range(linhas - 2)]
    for i in range(linhas - 2):
        for j in range(colunas - 2):
            soma = 0.0
            for fi in range(3):
                for fj in range(3):
                    soma += entrada[i + fi][j + fj] * filtro[fi][fj]
            saida[i][j] = soma
    return saida
