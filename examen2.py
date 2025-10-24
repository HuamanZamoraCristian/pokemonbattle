import random
import string

# Función para generar una palabra aleatoria de 4 letras
def generar_palabra():
    return ''.join(random.choices(string.ascii_lowercase, k=4))

# Función para verificar si una palabra contiene una vocal
def contiene_vocal(palabra):
    vocales = 'aeiou'
    return any(caracter in vocales for caracter in palabra)

# Función para dividir la matriz recursivamente
def dividir_y_contar(matriz):
    # Caso base: si la matriz tiene tamaño 1x1, verificar esa única palabra
    if len(matriz) == 1 and len(matriz[0]) == 1:
        return 1 if contiene_vocal(matriz[0][0]) else 0
    
    # Caso recursivo: dividir la matriz en 4 cuadrantes
    mitad = len(matriz) // 2
    sub_matrices = [
        [fila[:mitad] for fila in matriz[:mitad]],  # cuadrante superior izquierdo
        [fila[mitad:] for fila in matriz[:mitad]],  # cuadrante superior derecho
        [fila[:mitad] for fila in matriz[mitad:]],  # cuadrante inferior izquierdo
        [fila[mitad:] for fila in matriz[mitad:]]   # cuadrante inferior derecho
    ]
    
    # Contar recursivamente las palabras con vocales en cada sub-matriz
    conteo = 0
    for sub_matriz in sub_matrices:
        conteo += dividir_y_contar(sub_matriz)
    
    return conteo

# Función principal para crear y mostrar la matriz, y contar las palabras con vocales
def main():
    # Pedir al usuario el tamaño de la matriz
    n = int(input("Ingrese el tamaño de la matriz (por ejemplo, 8 para una matriz de 8x8): "))
    
    # Generar la matriz
    matriz = [[generar_palabra() for _ in range(n)] for _ in range(n)]
    
    # Mostrar la matriz
    print("Matriz generada:")
    for fila in matriz:
        print(" ".join(fila))
    
    # Contar las palabras con vocales utilizando divide y vencerás
    conteo_palabras_con_vocales = dividir_y_contar(matriz)
    
    # Mostrar el resultado
    print(f"\nNúmero de palabras que contienen al menos una vocal: {conteo_palabras_con_vocales}")

# Ejecutar el programa
if __name__ == "__main__":
    main()
