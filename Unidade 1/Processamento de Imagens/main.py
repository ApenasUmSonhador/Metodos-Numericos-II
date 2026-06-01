from gauss_laplace import filtro_gaussiano_laplaciano
from gauss_sobel import filtro_gaussiano_sobel
if __name__ == "__main__":
    sep = "=" * 60
    print(sep)
    print("UNIDADE 1 - PROCESSAMENTO DE IMAGENS")
    print(sep)

    # Matriz de teste: quadrado 4x4 de valor 9 no meio de fundo 1.
    matriz_img = [
    [1,1,1,1,1,1,1,1,1,1],
    [1,1,1,1,1,1,1,1,1,1],
    [1,1,1,1,1,1,1,1,1,1],
    [1,1,1,9,9,9,9,1,1,1],
    [1,1,1,9,9,9,9,1,1,1],
    [1,1,1,9,9,9,9,1,1,1],
    [1,1,1,9,9,9,9,1,1,1],
    [1,1,1,1,1,1,1,1,1,1],
    [1,1,1,1,1,1,1,1,1,1],
    [1,1,1,1,1,1,1,1,1,1]
]
    gauss_lap = filtro_gaussiano_laplaciano(matriz_img)
    gauss_sob = filtro_gaussiano_sobel(matriz_img)
    print("Gauss+Laplaciano (255=borda):", gauss_lap)
    print()
    print("Gauss+Sobel (1=borda):       ", gauss_sob)