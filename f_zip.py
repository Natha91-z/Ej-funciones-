nombre = ['Juan', 'María', 'Pedro']
edad = [25, 30, 35]
ciudad = ['Madrid', 'Barcelona', 'Valencia']


# Usando zip para combinar las listas

personas = zip(nombre, edad, ciudad)

# iterar sobre resultado de zip
for persona in personas:
    print(persona)
    