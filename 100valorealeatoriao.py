import random

def gerar_array_aleatorio(tamanho, minimo, maximo):
    return [random.randint(minimo, maximo) for _ in range(tamanho)]

def busca_linear(lista, valor):
    for elemento in lista:
        if elemento == valor:
            return True
    return False

array = gerar_array_aleatorio(100, 1, 100)
print(array)

busca = busca_linear(array, 60)

print(busca)

#Complexidade no pior caso eh O(n) - Ultimo valor
#Complexidade de espaco O(n)