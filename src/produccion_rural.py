"""
Mini sistema de produccion rural
Semana 8 - Ejercicios practicos de logica y resolucion de problemas

Este programa permite registrar la produccion de leche y maiz durante varios dias.
Luego calcula totales, promedios y genera alertas si la produccion promedio es baja.

El codigo esta escrito de manera sencilla para que los estudiantes puedan leerlo,
ejecutarlo, comprenderlo y mejorarlo.
"""


def pedir_numero_positivo(mensaje):
    """
    Pide un numero al usuario y valida que no sea negativo.

    Parametro:
        mensaje: texto que se muestra al usuario.

    Retorna:
        Un numero decimal mayor o igual a cero.
    """
    while True:
        try:
            valor = float(input(mensaje))
            if valor < 0:
                print("Error: el valor no puede ser negativo. Intente de nuevo.")
            else:
                return valor
        except ValueError:
            print("Error: debe ingresar un numero valido. Intente de nuevo.")


def registrar_produccion(dias):
    """
    Registra la produccion de leche y maiz durante una cantidad de dias.

    Parametro:
        dias: numero de dias que se van a registrar.

    Retorna:
        total_leche y total_maiz.
    """
    total_leche = 0
    total_maiz = 0
    lista_leche = []
    lista_maiz = []

    for dia in range(1, dias + 1):
        print("\nDia", dia)
        leche = pedir_numero_positivo("Ingrese litros de leche producidos: ")
        maiz = pedir_numero_positivo("Ingrese kilos de maiz cosechados: ")

        total_leche += leche
        total_maiz += maiz
        lista_leche.append(leche)
        lista_maiz.append(maiz)

    return total_leche, total_maiz, lista_leche, lista_maiz


def mostrar_reporte(dias, total_leche, total_maiz):
    """
    Calcula promedios y muestra el reporte final.
    Tambien genera alertas si los promedios son bajos.
    Adicionalmente, muestra el dia con mayor y menor produccion de leche y maiz.
    """
    promedio_leche = total_leche / dias
    promedio_maiz = total_maiz / dias

    print("\n==============================")
    print("REPORTE FINAL DE PRODUCCION")
    print("==============================")
    print("Dias registrados:", dias)
    print("Total de leche:", total_leche, "litros")
    print("Promedio diario de leche:", promedio_leche, "litros")
    print("Total de maiz:", total_maiz, "kilos")
    print("Promedio diario de maiz:", promedio_maiz, "kilos")

    print("\nAlertas:")
    if promedio_leche < 8:
        print("- Alerta: la produccion promedio de leche es baja.")
    else:
        print("- La produccion promedio de leche es adecuada.")

    if promedio_maiz < 20:
        print("- Alerta: la produccion promedio de maiz es baja.")
    else:
        print("- La produccion promedio de maiz es adecuada.")


def mostrar_mayor_menor(dias, lista_leche, lista_maiz):
    """
    Muestra el dia con mayor y menor produccion de leche y maiz.
    """
    if not lista_leche or not lista_maiz:
        print("No hay datos registrados para mostrar mayor y menor producción.")
        return
    max_leche = max(lista_leche)
    min_leche = min(lista_leche)
    dia_max_leche = lista_leche.index(max_leche) + 1
    dia_min_leche = lista_leche.index(min_leche) + 1
    max_maiz = max(lista_maiz)
    min_maiz = min(lista_maiz)
    dia_max_maiz = lista_maiz.index(max_maiz) + 1
    dia_min_maiz = lista_maiz.index(min_maiz) + 1
    print("\n--- Produccion de leche ---")
    print(f"Dia con mayor produccion de leche: Dia {dia_max_leche} ({max_leche} litros)")
    print(f"Dia con menor produccion de leche: Dia {dia_min_leche} ({min_leche} litros)")
    print("\n--- Produccion de maiz ---")
    print(f"Dia con mayor cosecha de maiz: Dia {dia_max_maiz} ({max_maiz} kilos)")
    print(f"Dia con menor cosecha de maiz: Dia {dia_min_maiz} ({min_maiz} kilos)")


def main():
    """
    Funcion principal del programa.
    Organiza el flujo completo de ejecucion.
    """
    print("MINI SISTEMA DE PRODUCCION RURAL")
    print("Este programa registra leche y maiz durante varios dias.")

    dias = 0
    total_leche = 0
    total_maiz = 0
    lista_leche = []
    lista_maiz = []

    while True:
        print("\nMENU PRINCIPAL")
        print("1. Registrar produccion")
        print("2. Ver reporte general")
        print("3. Ver mayor y menor produccion")
        print("4. Salir")
        opcion = input("Seleccione una opcion: ")

        if opcion == "1":
            dias = int(pedir_numero_positivo("\nIngrese la cantidad de dias a registrar: "))
            if dias == 0:
                print("No se puede calcular produccion con cero dias.")
                continue
            total_leche, total_maiz, lista_leche, lista_maiz = registrar_produccion(dias)
            print("Registro completado.")
        elif opcion == "2":
            if dias == 0 or not lista_leche or not lista_maiz:
                print("Primero debe registrar la produccion.")
            else:
                mostrar_reporte(dias, total_leche, total_maiz)
        elif opcion == "3":
            if dias == 0 or not lista_leche or not lista_maiz:
                print("Primero debe registrar la produccion.")
            else:
                mostrar_mayor_menor(dias, lista_leche, lista_maiz)
        elif opcion == "4":
            print("Saliendo del programa.")
            break
        else:
            print("Opcion no valida. Intente de nuevo.")


if __name__ == "__main__":
    main()
