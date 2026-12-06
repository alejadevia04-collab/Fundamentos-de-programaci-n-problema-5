#============================================================
# Nombre del estudiante: Wendy Alejandra Devia Chala
# Grupo: 213022B_2204
# Programa: Ingeniería en Inteligencia Artificial y Ciencia de Datos
# Código fuente: Autoría propia
#============================================================

def calcular_y_clasificar_jornada(horas_diarias):
    """
    Suma las horas trabajadas de lunes a viernes y clasifica la jornada laboral.
    -Si total_horas >40: Sobretiempo
    -Si total_horas <40: Horario estandar
    """
    total_horas = sum(horas_diarias)

    if total_horas > 40:
        clasificación = "Sobretiempo"
    else:
        clasificación = "Horario estandar"

    return total_horas, clasificación

def mostrar_reporte_semanal (matriz):
    """
    Recorre la matriz [Nombre, Lunes, Martes, Miercoles, Jueves, Viernes] muestra el calculo / clasificación por recurso y muestra el resultado.
    """
    print(f"{'Recurso':<12}{'Total horas':<14}{'clasificación'}")
    print("-" * 44)

    for recurso in matriz:
        nombre = recurso[0]
        horas_semana = recurso[1:6]  #Lunes a Viernes

        total_horas, clasificación = calcular_y_clasificar_jornada(horas_semana)
        print(f"{nombre:<12}{total_horas:<14}{clasificación}")

def main():
    #Matriz con 4 recursos: [Nombre, Lunes, Martes, Miercoles, Jueves, Viernes]
    matriz_horas= [
        ["Sara", 8, 8, 8, 8, 8],
        ["Victoria", 9, 9, 8, 8, 8],
        ["Jimena", 7, 8, 7, 8, 6],
        ["Ana", 10, 8, 9, 8, 6]
    ]

    mostrar_reporte_semanal(matriz_horas)

if __name__ == "__main__":
    main()