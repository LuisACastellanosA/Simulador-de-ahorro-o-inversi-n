# Simulador de ahorro o inversión
Programa de consola en Python que simula el crecimiento de un ahorro o inversión mes a mes, aplicando interés compuesto con una pequeña variación anual aleatoria en la tasa. A partir del monto mensual, la tasa y una meta del usuario, indica en qué mes se alcanza y permite guardar cada simulación para compararla luego con otros escenarios.

## Problema que busca resolver
Muchas personas posponen ahorrar ya que no logran visualizar el efecto real que tienen el tiempo y el interés compuesto sobre su dinero. Sin herramientas que muestren el crecimiento de forma concreta, es difícil entender por qué empezar a ahorrar antes (incluso con una cantidad mínima de dinero) hace diferencias a largo plazo, o por qué conviene mover el ahorro de algo que no te trae ganancias a uno que sí.

## Contexto
Según la Encuesta Nacional de Inclusión Financiera (ENIF) 2024 del INEGI, 33.6% de la población mexicana de 18 a 70 años no cuenta con ningún tipo de ahorro. De quienes sí ahorran, apenas 8.2% lo hace exclusivamente en instrumentos formales (los que realmente generan rendimientos), mientras que 36.6% ahorra solo de manera informal (por ejemplo, guardado en casa o en tandas), donde el dinero no crece con el tiempo.

"Fuente: INEGI, Encuesta Nacional de Inclusión Financiera (ENIF) 2024."
https://www.inegi.org.mx/contenidos/saladeprensa/boletines/2025/enif/ENIF2024_CP.pdf

## La importancia de esto
Considero que sería de gran ayuda tener una herramienta fácil de usar que muestre, mes a mes, cómo crece un ahorro según el monto depositado y la tasa de interés aplicada. Esto puede ayudar a que estudiantes y personas que apenas comienzan su vida financiera entiendan el efecto del interés compuesto y se motiven a plantearse metas de ahorro medibles y realistas. Considero que esto se debería enseñar de forma práctica a todos en general.

## Función / Objetivo
Simular el crecimiento de un ahorro o inversión a partir de datos definidos por el usuario, mostrando su evolución con el tiempo y si es posible alcanzar la meta que se estableció.

## Cómo ejecutarlo
1. Tener instalado Python 3.
2. Ejecutar `Sim_ahorro_inversion.py`.
3. El archivo `historial.txt` se crea automáticamente en la misma carpeta la primera vez que se guarda una simulación.

## Pseudocódigo

```text
1. Inicio
2. DEFINIR resultados_sesion = matriz vacía
3. DEFINIR otra_simulacion = verdadero
4. MIENTRAS otra_simulacion sea verdadero
   4.1. PEDIR nombre_meta (no vacío, no solo números, máximo 30 caracteres)
   4.2. PEDIR ahorro_mensual, tasa_anual, meta y años (validando que sean
        números válidos, no negativos y años máximo 100)
   4.3. SI tasa_anual > 20 ENTONCES MOSTRAR aviso de tasa poco realista
   4.4. DEFINIR saldo = 0, tasas_anuales = lista vacía,
        matriz_anual = matriz vacía, mes_meta = -1, mes_actual = 0
   4.5. PARA año DESDE 1 HASTA años
        4.5.1. CALCULAR tasa_del_año = tasa_anual + número aleatorio
               entre -2 y 2 (sin variación si tasa_anual es 0)
        4.5.2. SI tasa_del_año < 0 ENTONCES tasa_del_año = 0
        4.5.3. AGREGAR tasa_del_año a tasas_anuales
        4.5.4. CALCULAR tasa_mensual = (tasa_del_año / 100) / 12
        4.5.5. PARA mes DESDE 1 HASTA 12
               - SUMAR ahorro_mensual a saldo
               - SUMAR (saldo * tasa_mensual) a saldo
               - SUMAR 1 a mes_actual
               - SI saldo >= meta Y mes_meta == -1 ENTONCES
                 mes_meta = mes_actual
        4.5.6. AGREGAR [año, tasa_del_año, total aportado, saldo]
               a matriz_anual
   4.6. MOSTRAR matriz_anual como tabla (recorriendo renglones y columnas)
   4.7. MOSTRAR tasa promedio, saldo final, total aportado e intereses
   4.8. SI mes_meta == -1 ENTONCES
            MOSTRAR porcentaje alcanzado y cuánto falta
        SINO SI mes_meta <= mitad del plazo ENTONCES
            MOSTRAR "meta alcanzada en menos de la mitad del plazo"
        SINO SI mes_meta <= 90% del plazo ENTONCES
            MOSTRAR "meta alcanzada antes de que termine el plazo"
        SINO
            MOSTRAR "meta alcanzada con poco margen"
   4.9. AGREGAR [número, nombre_meta, saldo final, mes_meta]
        a resultados_sesion
   4.10. SI el usuario quiere guardar ENTONCES
         ABRIR "historial.txt" en modo agregar y ESCRIBIR los datos
         separados por " | "
   4.11. SI el usuario quiere ver el historial ENTONCES
         - ABRIR "historial.txt" en modo lectura
         - PARA CADA línea: SEPARAR los datos y MOSTRARLOS
         - MOSTRAR total de simulaciones, metas alcanzadas y mayor saldo
         - SI el usuario quiere borrarlo ENTONCES
           ABRIR "historial.txt" en modo escritura (queda vacío)
   4.12. PREGUNTAR si quiere otra simulación
5. SI resultados_sesion tiene más de un renglón ENTONCES
   5.1. MOSTRAR cada simulación y cuál tuvo el mayor saldo final
6. Fin
```

## Funciones y herramientas de Python utilizadas

### Bibliotecas
| Función | Para qué la uso en el programa | Referencia |
|---|---|---|
| `random.uniform(a, b)` | Genera la variación aleatoria de la tasa de cada año, entre -2 y 2 puntos. | [docs.python.org](https://docs.python.org/3/library/random.html#random.uniform) |
| `math.isfinite(x)` | Rechaza valores como `inf` o `nan` cuando el usuario captura un número. | [docs.python.org](https://docs.python.org/3/library/math.html#math.isfinite) |
| `os.path.abspath(ruta)` | Obtiene la ruta completa del archivo del programa. | [docs.python.org](https://docs.python.org/3/library/os.path.html#os.path.abspath) |
| `os.path.dirname(ruta)` | Obtiene la carpeta donde está el programa. | [docs.python.org](https://docs.python.org/3/library/os.path.html#os.path.dirname) |
| `os.path.join(carpeta, nombre)` | Une la carpeta y el nombre para que `historial.txt` siempre se guarde junto al programa. | [docs.python.org](https://docs.python.org/3/library/os.path.html#os.path.join) |

### Manejo de archivos
| Función | Para qué la uso en el programa | Referencia |
|---|---|---|
| `open(archivo, "a")` | Agrega una simulación al final del historial sin borrar las anteriores. | [docs.python.org](https://docs.python.org/3/library/functions.html#open) |
| `open(archivo, "r")` y `readlines()` | Lee todas las líneas del historial para mostrarlas. | [docs.python.org](https://docs.python.org/3/library/io.html#io.IOBase.readlines) |
| `open(archivo, "w")` | Vacía el historial cuando el usuario decide borrarlo. | [docs.python.org](https://docs.python.org/3/library/functions.html#open) |
| `FileNotFoundError` | Evita que el programa falle si el historial todavía no existe. | [docs.python.org](https://docs.python.org/3/library/exceptions.html#FileNotFoundError) |

### Métodos de cadenas
| Método | Para qué lo uso en el programa | Referencia |
|---|---|---|
| `strip()` | Quita espacios al inicio y al final de lo que escribe el usuario. | [docs.python.org](https://docs.python.org/3/library/stdtypes.html#str.strip) |
| `lower()` | Acepta "S" o "N" en mayúscula en las preguntas de sí o no. | [docs.python.org](https://docs.python.org/3/library/stdtypes.html#str.lower) |
| `replace(viejo, nuevo)` | Quita comas, el signo $ y el carácter "\|" de lo que escribe el usuario. | [docs.python.org](https://docs.python.org/3/library/stdtypes.html#str.replace) |
| `isdigit()` | Evita que el nombre de la meta sea solo números. | [docs.python.org](https://docs.python.org/3/library/stdtypes.html#str.isdigit) |
| `upper()` | Pone en mayúscula la primera letra del nombre de la meta. | [docs.python.org](https://docs.python.org/3/library/stdtypes.html#str.upper) |
| `ljust(ancho)` | Alinea las columnas de la tabla por año. | [docs.python.org](https://docs.python.org/3/library/stdtypes.html#str.ljust) |
| `join(lista)` | Une los datos de una simulación con " \| " para guardarlos en una sola línea. | [docs.python.org](https://docs.python.org/3/library/stdtypes.html#str.join) |
| `split(separador)` | Separa cada línea del historial en sus datos. | [docs.python.org](https://docs.python.org/3/library/stdtypes.html#str.split) |
| `startswith(texto)` | Encuentra el dato del saldo final y si la meta se alcanzó. | [docs.python.org](https://docs.python.org/3/library/stdtypes.html#str.startswith) |

### Otras funciones integradas
| Función | Para qué la uso en el programa | Referencia |
|---|---|---|
| `sum(lista)` y `len(lista)` | Calculan la tasa promedio a partir de la lista `tasas_anuales`. | [docs.python.org](https://docs.python.org/3/library/functions.html#sum) |
| `int()` y `float()` con `ValueError` | Convierten lo que escribe el usuario a número y detectan cuando no es válido. | [docs.python.org](https://docs.python.org/3/library/exceptions.html#ValueError) |
