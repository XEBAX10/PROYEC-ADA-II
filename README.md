# Proyecto - ADA II

Integrantes: 
- Kevin Alexander Marín Henao - 202160364
-
-
-

Implementacion del Problema de Particion para la materia Analisis y Diseno de Algoritmos II.

## Objetivo

Resolver el Problema de Particion:

"Dado un conjunto de numeros, dividirlo en dos subconjuntos cuya suma sea lo mas equilibrada posible (minimizando la diferencia absoluta entre ambas sumas)."

Se implementan dos estrategias:

1. Programacion Dinamica (DP): encuentra solucion optima.
2. Algoritmo Voraz (Greedy): heuristica rapida que no siempre es optima.

## Estructura del proyecto

- `Particion.py`: implementacion completa de ambos metodos, comparacion y menu interactivo.
- `Enunciado.md`: enunciado del proyecto.
- `README.md`: documentacion del proyecto.

## Requisitos para ejecutar

- Python 3.10+ (recomendado usar el entorno virtual del proyecto).

## Como ejecutar

Desde la carpeta raiz del proyecto:

```powershell
python Particion.py
```

Si usas el entorno virtual del repositorio en Windows:

```powershell
.\.venv\Scripts\Activate.ps1
python Particion.py
```

## Funcionalidades del programa

Al iniciar, el menu permite:

1. Ejecutar todos los ejemplos predefinidos.
2. Comparar DP vs Voraz con un conjunto propio.
3. Ejecutar solo Programacion Dinamica.
4. Ejecutar solo Algoritmo Voraz.
0. Salir.

El programa solicita numeros enteros positivos separados por espacios y valida la entrada.

## Enfoques implementados

### 1) Programacion Dinamica

- Idea: construir una tabla booleana `dp[i][j]` que indica si es posible obtener suma `j` usando los primeros `i` elementos.
- Luego se reconstruye el subconjunto elegido para obtener la mejor suma posible cercana a la mitad del total.
- Garantia: produce una particion optima.

Complejidad:

- Tiempo: `O(n * S)`
- Espacio: `O(n * S)`

Donde:

- `n` = cantidad de elementos.
- `S` = suma total de los elementos.

### 2) Algoritmo Voraz

- Idea: ordenar de mayor a menor y asignar cada elemento al subconjunto con menor suma actual.
- Es eficiente y simple, pero no garantiza optimalidad.

Complejidad:

- Tiempo: `O(n log n)`
- Espacio: `O(n)`

## Casos de prueba incluidos

El archivo `Particion.py` incluye varios casos predefinidos, entre ellos:

- Casos con particion perfecta.
- Casos con suma impar.
- Caso donde el metodo Voraz falla frente a DP.

## Ejemplo de salida esperada

Para cada metodo se muestra:

- Conjunto original.
- Suma total y mitad ideal.
- Subconjunto 1 y su suma.
- Subconjunto 2 y su suma.
- Diferencia absoluta final.
- Complejidad temporal y espacial del metodo.
