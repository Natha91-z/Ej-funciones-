# map y lambda se crea una lista de numeros

numeros = [1, 2, 3, 4, 5]

# obtener el cuadrado de cada numero

cuadrados = list(map(lambda x: x**2, numeros))
print("Cuadrados:", cuadrados)

# filter y lambda se crea una lista de numeros pares

pares = list(filter(lambda x: x % 2 == 0, numeros))
print("Números pares:", pares)
