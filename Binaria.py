
def calcular_centro(izq, der):
    return (izq + der) // 2

def busqueda_binaria(lista, n):
    left = 0
    right = len(lista) - 1
    found = False

    while not found and left <= right:

        cen = calcular_centro(left, right)
        
        if lista[cen] == n:
            found = True
        elif lista[cen] < n:
            left = cen + 1
        else:
            right = cen - 1
            
    return found

mi_lista = [1, 3, 5, 7, 9, 11, 15, 20]
try:
    numero_a_buscar = int(input("Ingrese el numero que desea buscar: "))
    
    if busqueda_binaria(mi_lista, numero_a_buscar):
        print("Resultado: Encontrado")
    else:
        print("Resultado: No encontrado")
except ValueError:
    print("Error: Por favor, ingrese solo números enteros.")