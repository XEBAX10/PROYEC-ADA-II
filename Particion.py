# ============================================================
#  PROBLEMA DE PARTICION - ADA2
#  Algoritmos y Complejidad - Universidad del Valle
#  Problema NP: dividir un conjunto en dos subconjuntos
#  con suma lo mas equilibrada posible.
#
#  Estrategias implementadas:
#    1. Programacion Dinamica  -> O(n * S) tiempo, O(n * S) espacio
#    2. Algoritmo Voraz        -> O(n log n) tiempo,  O(n)    espacio
# ============================================================

from collections import namedtuple

ResultadoParticion = namedtuple(
    'ResultadoParticion',
    ['subconjunto1', 'subconjunto2', 'suma1', 'suma2', 'diferencia']
)


# ============================================================
# SECCION 1: PROGRAMACION DINAMICA
# ============================================================

def _construir_tabla_dp(nums, half):
    """
    Construye la tabla DP de (n+1) x (half+1).

    dp[i][j] = True  si existe un subconjunto de nums[0..i-1]
               cuya suma sea exactamente j.

    Base:  dp[i][0] = True para todo i  (suma 0 siempre es posible).
    Recurrencia:
        dp[i][j] = dp[i-1][j]                           (no incluir nums[i-1])
                 | dp[i-1][j - nums[i-1]]  si j >= nums[i-1]   (incluirlo)
    """
    n = len(nums)
    # Inicializar toda la tabla en False
    dp = [[False] * (half + 1) for _ in range(n + 1)]

    # Caso base: suma 0 es alcanzable sin importar cuantos elementos tengamos
    for i in range(n + 1):
        dp[i][0] = True

    # Llenar la tabla fila por fila
    for i in range(1, n + 1):
        for j in range(1, half + 1):
            # Opcion 1: no incluir el elemento actual
            dp[i][j] = dp[i - 1][j]
            # Opcion 2: incluir el elemento actual (solo si cabe)
            if j >= nums[i - 1]:
                dp[i][j] = dp[i][j] or dp[i - 1][j - nums[i - 1]]

    return dp


def _reconstruir_subconjunto(nums, dp, best_sum):
    """
    Retrocede sobre la tabla DP para determinar que indices
    forman el subconjunto de suma best_sum.

    Retorna (indices_elegidos, subconjunto1, subconjunto2).
    Usa indices para manejar correctamente elementos duplicados.
    """
    n = len(nums)
    elegidos = set()
    j = best_sum

    for i in range(n, 0, -1):
        # Si dp[i-1][j] es False, el elemento nums[i-1] fue incluido
        if not dp[i - 1][j]:
            elegidos.add(i - 1)
            j -= nums[i - 1]

    subconjunto1 = [nums[i] for i in sorted(elegidos)]
    subconjunto2 = [nums[i] for i in range(n) if i not in elegidos]

    return subconjunto1, subconjunto2


def particion_dp(nums):
    """
    Solucion por Programacion Dinamica al Problema de Particion.

    Encuentra la particion en dos subconjuntos tal que la diferencia
    entre sus sumas sea minima (optima garantizada).

    Complejidad temporal : O(n * S)   donde S = suma total
    Complejidad espacial : O(n * S)
    """
    if not nums:
        return ResultadoParticion([], [], 0, 0, 0)

    total = sum(nums)
    half  = total // 2

    # Construir tabla DP
    dp = _construir_tabla_dp(nums, half)

    # Encontrar la mejor suma alcanzable <= half
    best_sum = 0
    for j in range(half, -1, -1):
        if dp[len(nums)][j]:
            best_sum = j
            break

    # Reconstruir los subconjuntos a partir de la tabla
    sub1, sub2 = _reconstruir_subconjunto(nums, dp, best_sum)

    suma1 = sum(sub1)
    suma2 = sum(sub2)

    return ResultadoParticion(sub1, sub2, suma1, suma2, abs(suma1 - suma2))


# ============================================================
# SECCION 2: ALGORITMO VORAZ
# ============================================================

def particion_voraz(nums):
    """
    Solucion Voraz al Problema de Particion.

    Criterio de seleccion: ordenar de mayor a menor y asignar
    cada elemento al subconjunto con menor suma actual.

    NO garantiza optimalidad en todos los casos.
    Es una heuristica eficiente para instancias grandes.

    Complejidad temporal : O(n log n)  por el ordenamiento
    Complejidad espacial : O(n)
    """
    if not nums:
        return ResultadoParticion([], [], 0, 0, 0)

    # Ordenar indices por valor descendente para mantener trazabilidad
    indices_ordenados = sorted(range(len(nums)), key=lambda i: nums[i], reverse=True)

    sub1, sub2 = [], []
    suma1, suma2 = 0, 0

    for i in indices_ordenados:
        if suma1 <= suma2:
            sub1.append(nums[i])
            suma1 += nums[i]
        else:
            sub2.append(nums[i])
            suma2 += nums[i]

    return ResultadoParticion(sub1, sub2, suma1, suma2, abs(suma1 - suma2))


# ============================================================
# SECCION 3: CASOS DE PRUEBA Y PRESENTACION
# ============================================================

CASOS_PRUEBA = [
    {
        "nums": [1, 5, 11, 5],
        "desc": "Particion perfecta clasica"
    },
    {
        "nums": [1, 2, 3, 4],
        "desc": "Suma par, particion exacta posible"
    },
    {
        "nums": [3, 1, 4, 2, 2, 1],
        "desc": "Suma impar, diferencia minima = 1"
    },
    {
        "nums": [7, 5, 5, 4, 4, 3, 3, 1],
        "desc": "Caso donde el Voraz falla (diff=2 vs diff=0 del DP)"
    },
    {
        "nums": [4, 5, 6, 7, 8],
        "desc": "Particion perfecta con enteros consecutivos"
    },
]


def _linea(car='=', ancho=62):
    return car * ancho


def mostrar_resultado(nums, resultado, nombre_metodo, complejidad_tiempo, complejidad_espacio):
    """Imprime el resultado de un metodo de forma estructurada."""
    r = resultado
    print(_linea('-'))
    print(f"  Metodo : {nombre_metodo}")
    print(_linea('-'))
    print(f"  Conjunto original : {nums}")
    print(f"  Suma total        : {sum(nums)}   |  Mitad ideal: {sum(nums) / 2:.1f}")
    print(f"  Subconjunto 1     : {r.subconjunto1}")
    print(f"  Suma 1            : {r.suma1}")
    print(f"  Subconjunto 2     : {r.subconjunto2}")
    print(f"  Suma 2            : {r.suma2}")
    print(f"  Diferencia        : |{r.suma1} - {r.suma2}| = {r.diferencia}")
    print(f"  Complejidad       : Tiempo {complejidad_tiempo} | Espacio {complejidad_espacio}")
    print(_linea('-'))


def comparar_metodos(nums):
    """Ejecuta ambos metodos sobre nums e imprime una comparacion."""
    total = sum(nums)
    print()
    print(_linea())
    print(f"  CONJUNTO : {nums}")
    print(f"  Suma total = {total}  |  Mitad ideal = {total / 2:.1f}")
    print(_linea())

    res_dp     = particion_dp(nums)
    res_voraz  = particion_voraz(nums)

    mostrar_resultado(nums, res_dp,
                      "Programacion Dinamica",
                      "O(n * S)", "O(n * S)")
    mostrar_resultado(nums, res_voraz,
                      "Algoritmo Voraz (Greedy)",
                      "O(n log n)", "O(n)")

    print()
    print("  >>> COMPARACION DE RESULTADOS <<<")
    print(f"  DP    -> diferencia: {res_dp.diferencia}")
    print(f"  Voraz -> diferencia: {res_voraz.diferencia}")
    if res_dp.diferencia < res_voraz.diferencia:
        print(f"  ** Programacion Dinamica obtuvo MEJOR resultado **")
        print(f"     (diferencia {res_dp.diferencia} vs {res_voraz.diferencia})")
    elif res_dp.diferencia == res_voraz.diferencia:
        print(f"  ** Ambos metodos obtuvieron la misma diferencia ({res_dp.diferencia}) **")
    else:
        print(f"  ** Voraz obtuvo mejor resultado en este caso **")
        print(f"     (diferencia {res_voraz.diferencia} vs {res_dp.diferencia})")
    print(_linea())


# ============================================================
# SECCION 4: MENU PRINCIPAL
# ============================================================

def _leer_conjunto():
    """Pide al usuario una lista de enteros positivos."""
    while True:
        entrada = input("  Ingrese numeros enteros positivos separados por espacios: ").strip()
        if not entrada:
            print("  Error: el conjunto no puede estar vacio.")
            continue
        try:
            nums = list(map(int, entrada.split()))
            if any(n <= 0 for n in nums):
                print("  Error: todos los numeros deben ser positivos.")
                continue
            return nums
        except ValueError:
            print("  Error: ingrese solo numeros enteros positivos separados por espacios.")


def menu_ejemplos():
    """Ejecuta y muestra todos los casos de prueba predefinidos."""
    print()
    print(_linea())
    print("  CASOS DE PRUEBA PREDEFINIDOS")
    print(_linea())
    for idx, caso in enumerate(CASOS_PRUEBA, start=1):
        nums = caso["nums"]
        desc = caso["desc"]
        print(f"\n  Ejemplo {idx}: {desc}")
        comparar_metodos(nums)
        input("  [Enter para continuar...]")


def menu_personalizado():
    """Permite al usuario ingresar su propio conjunto."""
    print()
    print(_linea())
    print("  CONJUNTO PERSONALIZADO")
    print(_linea())
    nums = _leer_conjunto()
    comparar_metodos(nums)


def menu_solo_dp():
    """Ejecuta solo la solucion DP sobre un conjunto ingresado por el usuario."""
    print()
    print(_linea())
    print("  SOLUCION - PROGRAMACION DINAMICA")
    print(_linea())
    nums = _leer_conjunto()
    res = particion_dp(nums)
    mostrar_resultado(nums, res,
                      "Programacion Dinamica",
                      "O(n * S)", "O(n * S)")


def menu_solo_voraz():
    """Ejecuta solo la solucion Voraz sobre un conjunto ingresado por el usuario."""
    print()
    print(_linea())
    print("  SOLUCION - ALGORITMO VORAZ")
    print(_linea())
    nums = _leer_conjunto()
    res = particion_voraz(nums)
    mostrar_resultado(nums, res,
                      "Algoritmo Voraz (Greedy)",
                      "O(n log n)", "O(n)")


def main():
    print()
    print(_linea())
    print("  PROBLEMA DE PARTICION - ADA2")
    print("  Algoritmos y Complejidad  |  Universidad del Valle")
    print(_linea())
    print("  Dado un conjunto de numeros, encontrar una particion")
    print("  en dos subconjuntos cuya diferencia de sumas sea minima.")
    print(_linea())

    opciones = {
        '1': ("Ejecutar todos los ejemplos predefinidos", menu_ejemplos),
        '2': ("Comparar DP vs Voraz con conjunto propio",  menu_personalizado),
        '3': ("Ejecutar solo Programacion Dinamica",       menu_solo_dp),
        '4': ("Ejecutar solo Algoritmo Voraz",             menu_solo_voraz),
        '0': ("Salir", None),
    }

    while True:
        print()
        print("  MENU PRINCIPAL")
        print(_linea('-'))
        for k, (desc, _) in opciones.items():
            print(f"  [{k}] {desc}")
        print(_linea('-'))

        opcion = input("  Seleccione una opcion: ").strip()

        if opcion not in opciones:
            print("  Opcion no valida. Intente de nuevo.")
            continue

        desc, accion = opciones[opcion]

        if opcion == '0':
            print("\n  Hasta luego.\n")
            break

        accion()


if __name__ == '__main__':
    main()
