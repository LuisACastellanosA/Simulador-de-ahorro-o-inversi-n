import math
import os
import random

# el historial se guarda siempre en la misma carpeta que este archivo .py
CARPETA_PROGRAMA = os.path.dirname(os.path.abspath(__file__))
ARCHIVO_HISTORIAL = os.path.join(CARPETA_PROGRAMA, "historial.txt")
VARIACION_MAXIMA = 2.0  # puntos porcentuales que puede variar la tasa por año
TASA_MINIMA = 0.0  # una cuenta de ahorro no paga intereses negativos
TASA_ALTA = 20.0  # arriba de este valor la tasa se considera poco realista
MESES_POR_ANIO = 12
ANIOS_MAXIMOS = 100  # tope para que la simulación no sea demasiado larga
PORCENTAJE_POCO_MARGEN = 90  # meta alcanzada después de este % del plazo
LARGO_MAXIMO_NOMBRE = 30  # caracteres permitidos en el nombre de la meta
ANCHO_COLUMNA = 15  # espacios de cada columna de la tabla anual
SEPARADOR = " | "  # separa los datos de cada línea del historial
ETIQUETA_SALDO = "Saldo final: $"


# ===== funciones de entrada =====

def pedir_numero(mensaje, es_entero, acepta_cero):
    """Pide un número y repite la pregunta hasta que sea válido.

    Recibe: mensaje, es_entero (bool), acepta_cero (bool).
    Devuelve: el número capturado (int o float).
    """
    numero = 0
    numero_valido = False
    while not numero_valido:
        texto = input(mensaje)
        # se aceptan comas y el signo $, por ejemplo $1,000
        texto = texto.strip().replace(",", "").replace("$", "")
        try:
            if es_entero:
                numero = int(texto)
            else:
                numero = float(texto)

            # isfinite descarta valores como "inf" o "nan"
            if not math.isfinite(numero):
                print("Eso no es un número válido, intenta de nuevo.")
            elif numero > 0:
                numero_valido = True
            elif numero == 0 and acepta_cero:
                numero_valido = True
            elif numero == 0:
                print("El valor no puede ser cero, intenta de nuevo.")
            else:
                print("El valor no puede ser negativo, intenta de nuevo.")
        except ValueError:
            print("Eso no es un número válido, intenta de nuevo.")
    return numero


def preguntar_si_no(mensaje):
    """Pregunta hasta recibir 's' o 'n'.

    Recibe: mensaje. Devuelve: True si la respuesta fue 's', False si fue 'n'.
    """
    respuesta = ""
    while respuesta != "s" and respuesta != "n":
        respuesta = input(mensaje).strip().lower()
        if respuesta != "s" and respuesta != "n":
            print("Responde solo con 's' o 'n'.")
    return respuesta == "s"


def pedir_datos():
    """Pide al usuario los datos de la simulación.

    Recibe: nada.
    Devuelve: nombre_meta, ahorro_mensual, tasa_anual, meta, anios.
    """
    nombre_meta = ""
    while nombre_meta == "":
        nombre_meta = input("¿Para qué estás ahorrando? "
                            "(ej. laptop, viaje) ")
        # se quita el | porque es el que separa los datos en el historial
        nombre_meta = nombre_meta.replace("|", "").replace("  ", " ")
        nombre_meta = nombre_meta.strip()
        if nombre_meta == "":
            print("Escribe para qué es tu ahorro, intenta de nuevo.")
        elif nombre_meta.isdigit():
            print("Escribe una palabra, no solo números.")
            nombre_meta = ""
        elif len(nombre_meta) > LARGO_MAXIMO_NOMBRE:
            print(f"Usa máximo {LARGO_MAXIMO_NOMBRE} caracteres.")
            nombre_meta = ""
    # primera letra en mayúscula sin cambiar el resto
    nombre_meta = nombre_meta[0].upper() + nombre_meta[1:]

    ahorro_mensual = pedir_numero("¿Cuánto puedes ahorrar cada mes? $",
                                  False, False)

    tasa_anual = pedir_numero("¿Cuál es la tasa de interés anual (%)? ",
                              False, True)
    if tasa_anual > TASA_ALTA:
        print(f"Aviso: una tasa mayor a {TASA_ALTA}% anual es poco común; "
              "el resultado puede ser demasiado optimista.")

    meta = pedir_numero("¿Cuál es tu meta de ahorro? $", False, False)

    anios = pedir_numero("¿En cuántos años quieres revisarlo? ",
                         True, False)
    while anios > ANIOS_MAXIMOS:
        print(f"El máximo es de {ANIOS_MAXIMOS} años, intenta de nuevo.")
        anios = pedir_numero("¿En cuántos años quieres revisarlo? ",
                             True, False)

    return nombre_meta, ahorro_mensual, tasa_anual, meta, anios


# ===== funciones de cálculo =====

def tasa_mensual_equivalente(tasa_anual):
    """Convierte una tasa anual en porcentaje a tasa mensual en decimal.

    Recibe: tasa_anual (en porcentaje). Devuelve: tasa mensual (en decimal).
    """
    return (tasa_anual / 100) / MESES_POR_ANIO


def simular_ahorro(ahorro_mensual, tasa_anual, meta, anios):
    """Simula mes a mes el crecimiento del ahorro con una tasa variable.

    Recibe: ahorro_mensual, tasa_anual, meta, anios.
    Devuelve: matriz_anual (cada renglón es [año, tasa aplicada,
    total aportado, saldo]), tasas_anuales (lista con la tasa de cada
    año) y mes_meta (-1 si no se alcanzó la meta).
    """
    saldo = 0.0
    tasas_anuales = []
    matriz_anual = []
    mes_meta = -1
    mes_actual = 0

    for anio in range(1, anios + 1):
        # la tasa varía un poco cada año, simulando un mercado real
        # con tasa 0% no hay intereses, así que no se aplica variación
        if tasa_anual == 0:
            variacion = 0.0
        else:
            variacion = random.uniform(-VARIACION_MAXIMA, VARIACION_MAXIMA)
        tasa_del_anio = tasa_anual + variacion
        if tasa_del_anio < TASA_MINIMA:
            tasa_del_anio = TASA_MINIMA
        tasas_anuales.append(tasa_del_anio)
        tasa_mensual = tasa_mensual_equivalente(tasa_del_anio)

        for mes in range(MESES_POR_ANIO):
            saldo += ahorro_mensual
            saldo += saldo * tasa_mensual
            mes_actual += 1
            if saldo >= meta and mes_meta == -1:
                mes_meta = mes_actual

        total_aportado = ahorro_mensual * mes_actual
        matriz_anual.append([anio, tasa_del_anio, total_aportado, saldo])

    return matriz_anual, tasas_anuales, mes_meta


def formatear_tiempo(total_meses):
    """Convierte una cantidad de meses en texto de años y meses.

    Recibe: total_meses. Devuelve: texto como '2 años y 1 mes'.
    """
    anios = total_meses // MESES_POR_ANIO
    meses = total_meses % MESES_POR_ANIO

    if anios == 1:
        texto_anios = "1 año"
    else:
        texto_anios = f"{anios} años"

    if meses == 1:
        texto_meses = "1 mes"
    else:
        texto_meses = f"{meses} meses"

    if anios == 0:
        return texto_meses
    elif meses == 0:
        return texto_anios
    else:
        return f"{texto_anios} y {texto_meses}"


# ===== funciones de salida =====

def mostrar_resultado(nombre_meta, matriz_anual, tasas_anuales, mes_meta,
                      meta, anios):
    """Muestra la tabla por año, los intereses y qué tan bien va la meta.

    Recibe: nombre_meta, matriz_anual, tasas_anuales, mes_meta, meta, anios.
    Devuelve: nada (imprime en pantalla).
    """
    total_meses = anios * MESES_POR_ANIO
    ultimo_renglon = matriz_anual[len(matriz_anual) - 1]
    total_aportado = ultimo_renglon[2]
    saldo_final = ultimo_renglon[3]
    intereses = saldo_final - total_aportado

    # la matriz se recorre renglón por renglón y columna por columna
    encabezados = ["Año", "Tasa (%)", "Aportado ($)", "Saldo ($)"]
    titulo = ""
    for encabezado in encabezados:
        titulo += encabezado.ljust(ANCHO_COLUMNA)
    print("\n" + titulo)

    for i in range(len(matriz_anual)):
        renglon = ""
        for j in range(len(matriz_anual[i])):
            valor = matriz_anual[i][j]
            if j == 0:
                texto_valor = str(valor)
            else:
                texto_valor = f"{valor:.2f}"
            renglon += texto_valor.ljust(ANCHO_COLUMNA)
        print(renglon)

    tasa_promedio = sum(tasas_anuales) / len(tasas_anuales)
    print(f"\nTasa promedio del periodo: {tasa_promedio:.2f}%")
    print(f"Saldo final tras {formatear_tiempo(total_meses)}: "
          f"${saldo_final:.2f}")
    print(f"Tú aportaste ${total_aportado:.2f} y los intereses "
          f"sumaron ${intereses:.2f}.\n")

    if mes_meta == -1:
        faltante = meta - saldo_final
        porcentaje = saldo_final / meta * 100
        print(f"No alcanzas tu meta ({nombre_meta}) dentro del "
              "periodo simulado.")
        print(f"Llegas al {porcentaje:.1f}% de la meta; "
              f"te faltan ${faltante:.2f}.")
    elif mes_meta <= total_meses / 2:
        print(f"¡Alcanzas tu meta ({nombre_meta}) en "
              f"{formatear_tiempo(mes_meta)}! "
              "Lo logras en menos de la mitad del plazo.")
    elif mes_meta <= total_meses * PORCENTAJE_POCO_MARGEN / 100:
        print(f"¡Alcanzas tu meta ({nombre_meta}) en "
              f"{formatear_tiempo(mes_meta)}! "
              "Lo logras antes de que termine el plazo.")
    else:
        print(f"¡Alcanzas tu meta ({nombre_meta}) en "
              f"{formatear_tiempo(mes_meta)}! "
              "Lo logras, aunque con poco margen.")


# ===== funciones de archivo =====

def guardar_simulacion(archivo, nombre_meta, ahorro_mensual, tasa_anual,
                       meta, anios, saldo_final, mes_meta):
    """Agrega una línea con los datos de la simulación al historial.

    Recibe: archivo, nombre_meta, ahorro_mensual, tasa_anual, meta, anios,
    saldo_final, mes_meta.
    Devuelve: nada.
    """
    if mes_meta == -1:
        texto_resultado = "No se alcanzó la meta"
    else:
        texto_resultado = f"Meta alcanzada en el mes {mes_meta}"

    datos = [f"Para: {nombre_meta}",
             f"Ahorro mensual: ${ahorro_mensual:.2f}",
             f"Tasa anual base: {tasa_anual:.2f}%",
             f"Meta: ${meta:.2f}",
             f"Plazo: {anios} años",
             f"{ETIQUETA_SALDO}{saldo_final:.2f}",
             texto_resultado]

    # modo "a": agrega al final sin borrar lo que ya estaba
    with open(archivo, "a", encoding="utf-8") as archivo_texto:
        archivo_texto.write(SEPARADOR.join(datos) + "\n")


def mostrar_historial(archivo):
    """Lee el historial, lo imprime y muestra un pequeño resumen.

    Recibe: archivo. Devuelve: nada (imprime en pantalla).
    """
    # modo "r": solo lectura; si el archivo no existe aún, no hay datos
    try:
        with open(archivo, "r", encoding="utf-8") as archivo_texto:
            lineas = archivo_texto.readlines()
    except FileNotFoundError:
        lineas = []

    total_simulaciones = 0
    metas_alcanzadas = 0
    mayor_saldo = 0.0
    for linea in lineas:
        linea = linea.strip()
        if linea != "":
            total_simulaciones += 1
            datos = linea.split(SEPARADOR)
            print(f"\n{total_simulaciones}. {datos[0]}")
            for k in range(1, len(datos)):
                print("   " + datos[k])

            if datos[len(datos) - 1].startswith("Meta alcanzada"):
                metas_alcanzadas += 1
            for dato in datos:
                if dato.startswith(ETIQUETA_SALDO):
                    saldo = float(dato[len(ETIQUETA_SALDO):])
                    if saldo > mayor_saldo:
                        mayor_saldo = saldo

    if total_simulaciones == 0:
        print("Todavía no hay simulaciones guardadas.")
    else:
        print(f"\nSimulaciones guardadas: {total_simulaciones} | "
              f"Metas alcanzadas: {metas_alcanzadas}")
        print(f"Mayor saldo final registrado: ${mayor_saldo:.2f}")


def borrar_historial(archivo):
    """Deja el historial vacío.

    Recibe: archivo. Devuelve: nada.
    """
    # modo "w": crea el archivo de nuevo, sin contenido
    with open(archivo, "w", encoding="utf-8") as archivo_texto:
        archivo_texto.write("")


# ===== programa principal =====

def main():
    """Ejecuta el simulador: pide datos, simula, muestra y guarda."""
    print("=== Simulador de Ahorro e Inversión ===")
    print("(la tasa de interés varía un poco cada año, "
          "simulando un mercado real)")

    # matriz: cada renglón es [número, nombre de la meta, saldo final,
    # mes en que se alcanzó la meta]
    resultados_sesion = []
    numero_simulacion = 0
    otra_simulacion = True
    while otra_simulacion:
        numero_simulacion += 1
        print(f"\n--- Simulación {numero_simulacion} ---")
        nombre_meta, ahorro_mensual, tasa_anual, meta, anios = pedir_datos()

        matriz_anual, tasas_anuales, mes_meta = simular_ahorro(
            ahorro_mensual, tasa_anual, meta, anios)

        mostrar_resultado(nombre_meta, matriz_anual, tasas_anuales,
                          mes_meta, meta, anios)

        saldo_final = matriz_anual[len(matriz_anual) - 1][3]
        resultados_sesion.append([numero_simulacion, nombre_meta,
                                  saldo_final, mes_meta])

        if preguntar_si_no("\n¿Quieres guardar esta simulación? (s/n) "):
            guardar_simulacion(ARCHIVO_HISTORIAL, nombre_meta, ahorro_mensual,
                               tasa_anual, meta, anios, saldo_final,
                               mes_meta)
            print("Simulación guardada.")

        if preguntar_si_no("¿Quieres ver simulaciones anteriores? (s/n) "):
            mostrar_historial(ARCHIVO_HISTORIAL)
            if preguntar_si_no("\n¿Quieres borrar el historial? (s/n) "):
                borrar_historial(ARCHIVO_HISTORIAL)
                print("Historial borrado.")

        otra_simulacion = preguntar_si_no(
            "\n¿Quieres hacer otra simulación? (s/n) ")

    # si hubo más de una simulación, se comparan usando la matriz
    if len(resultados_sesion) > 1:
        print("\n=== Comparación de tus simulaciones ===")
        mejor_resultado = resultados_sesion[0]
        for resultado in resultados_sesion:
            if resultado[3] == -1:
                texto_meta = "no alcanzó la meta"
            else:
                texto_meta = f"meta en {formatear_tiempo(resultado[3])}"
            print(f"Simulación {resultado[0]} ({resultado[1]}): "
                  f"saldo final ${resultado[2]:.2f}, {texto_meta}")
            if resultado[2] > mejor_resultado[2]:
                mejor_resultado = resultado
        print(f"La simulación con mayor saldo final fue la "
              f"{mejor_resultado[0]} ({mejor_resultado[1]}).")

    print("\n¡Gracias por usar el simulador!")


main()

