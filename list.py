print( ' Ejemplo de una lista ' )

# Filtrar los números pares y hacer una nueva lista con ellos

numeros = range(1, 10+1)

# Sin usar comprensión de listas

numeros_pares = []

# Iteramos cada elemento de la lista numeros
for numero in numeros:
    # Si el número es par, lo agregamos a la lista numeros_pares
    if numero % 2 == 0:
        numeros_pares.append(numero)    
        
print(f'Numeros pares sin comprensión de listas: {numeros_pares}')
