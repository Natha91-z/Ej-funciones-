print(' ordemaniento')

empleados = ['Juan', 'Ana', 'Pedro']
# Ordenar la lista de empleados alfabéticamente
empleados_ordenados = sorted(empleados)
print("Empleados ordenados alfabéticamente:", empleados_ordenados)


# ordenar un diccionario
empleados_dict = [
    {'nombre': 'Juan', 'edad': 30},
    {'nombre': 'Ana', 'edad': 25},  
    {'nombre': 'Pedro', 'edad': 35}
]

empleados_ordenados_por_salario = sorted(empleados_dict, key=lambda x: x['salario'])
print("Empleados ordenados por salario:", empleados_ordenados_por_salario)  
