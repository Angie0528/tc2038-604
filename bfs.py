import random
from copy import deepcopy

# MATRIZ FINAL
MatrizFinal = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 0]
]

# MATRIZ INICIAL
def generar_matriz_inicial():
    numeros = list(range(9))
    random.shuffle(numeros)
    return [numeros[i:i + 3] for i in range(0, 9, 3)]

# 0 Y SI SE PUEDE MOVER
def localizar_cero(estado):
    for i in range(3):
        for j in range(3):
            if estado[i][j] == 0:
                return (i, j)
    return None

def mov_arriba(estado, i, j):
    return i > 0
def mov_abajo(estado, i, j):
    return i < 2
def mov_derecha(estado, i, j):
    return j < 2
def mov_izquierda(estado, i, j):
    return j > 0

# MOVIMIENTOS
def mueve_de_arriba(estado, x, y):
    estado[x][y] = estado[x - 1][y]
    estado[x - 1][y] = 0

def mueve_de_abajo(estado, x, y):
    estado[x][y] = estado[x + 1][y]
    estado[x + 1][y] = 0

def mueve_de_derecha(estado, x, y):
    estado[x][y] = estado[x][y + 1]
    estado[x][y + 1] = 0

def mueve_de_izquierda(estado, x, y):
    estado[x][y] = estado[x][y - 1]
    estado[x][y - 1] = 0

# OTROS
def estado_a_tupla(estado):				#Ayuda a convertir la matriz en string para facilitar la busqueda
    return tuple(tuple(fila) for fila in estado)

def imprimir_estado(estado):
    for fila in estado:
        print(fila)
    print()

# MAIN
def X(estado, visitados=None, camino=None):		#Programa principal

    if visitados is None:				#Inicializa variables
        visitados = set()

    if camino is None:
        camino = []

    q = [] #FIFO
    q.append((deepcopy(estado), camino + [deepcopy(estado)])) #Agrega el estado inicial a la fila junto con el camino seguido

    while q:
        estado, camino_actual = q.pop(0)  # Saca el primer elemento de la fila
    
        # Final			#Llegamos a resolver el puzzle y regresamos el "camino' seguido
        if estado == MatrizFinal:
            return camino_actual

        clave = estado_a_tupla(estado)			#Convertimos el estado a string para buscarlo en la ruta de visitados

        if clave in visitados:				#Si lo encuentra en visitados termina la busqueda en esa rama
            continue

        visitados.add(clave)				#Si no lo encuentra lo agrega a la lista de visitados

        x, y = localizar_cero(estado)

        movimientos = [					# Definicion de los movimientos a realizar
            ("ARRIBA", mov_arriba, mueve_de_arriba),
            ("ABAJO", mov_abajo, mueve_de_abajo),
            ("DERECHA", mov_derecha, mueve_de_derecha),
            ("IZQUIERDA", mov_izquierda, mueve_de_izquierda),
        ]

        for nombre, puede_mover, mover in movimientos:	#Para cada movimiento de ARRIBA, ABAJO, DERECHA,IZQUIERDA va a ejecutar

            if puede_mover(estado, x, y):			#La validacion de que si existe un movimiento valido y de ser asi entonces ejecuta lo de abajo
                nuevo_estado = deepcopy(estado)			#1)Hace una copia del estado original de la funcion X
                mover(nuevo_estado, x, y)				#2)Ejecuta el movimiento si es posible
                nueva_clave = estado_a_tupla(nuevo_estado)		#3)Convierte el nuevo estado a string para buscarlo en la de visitados

                if nueva_clave not in visitados:			#4)Si lo encuentra en visitados termina la busqueda en esa rama
                    nuevo_camino = camino_actual + [deepcopy(nuevo_estado)]
                    q.append((nuevo_estado, nuevo_camino))		#5)Si no lo encuentra lo agrega a la lista de visitados y lo agrega a la fila para seguir buscando

    return None

#PRUEBA
estado_inicial = generar_matriz_inicial()

print("MATRIZ INICIAL:")
imprimir_estado(estado_inicial)

resultado = X(estado_inicial)

if resultado is not None:

    print("PUZZLE RESUELTO!")
    print("Numero de pasos:", len(resultado) - 1)

    for paso in range(len(resultado)):

        print("Paso:", paso)
        imprimir_estado(resultado[paso])

else:
    print("No se encontro solucion")
