# funcion split para separar una cadena en partes
# parsing de cadenas

cadena = "Hola mundo"
palabras = cadena.split()
print(palabras)

# Funcion find y replace 

posicion = cadena.find('mundo')
print(f'La palabra "mundo" se encuentra en la posición: {posicion}')

# Reemplazar con replace

nueva_cadena = cadena.replace('mundo', 'Python')

print(f'nueva cadena reemplazando {nueva_cadena}')