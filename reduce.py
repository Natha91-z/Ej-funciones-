# La funcion reduce: aplica una funcion acumulativa a los elementos de un iterable, reduciendolo a un solo valor.
from functools import reduce

suma_acumulativa = reduce(lambda x, y: x + y, [1, 2, 3, 4, 5])
print(f"Suma accumulative:, {suma_acumulativa}")

