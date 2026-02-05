

lista_trabajadores = ["Juan Pérez","María García","Carlos López","Ana Martínez","Pedro Rodríguez","Laura Hernández","Miguel Sánchez"
,"Isabel Gómez","Francisco Díaz","Elena Fernández"]
lista_sueldos=[]
archivo_nombre= "C:\\Users\\pv-alumno\\Downloads\\trabajadores\\trabajadores.txt"

def Asignar_sueldos(lista):
    global lista_sueldos
    import random as r

    for i in range (len(lista)):
        sueldo = r.randint(300000,2500000)
        lista_sueldos.append(sueldo)

        print(f"{lista_trabajadores[i]}, {sueldo}")


def Clasificar_sueldos():
    global lista_sueldos
    global lista_trabajadores
    cant_menores=[]
    cant_medios=[]
    cant_superiores=[]
    total=0

    for i in range(len(lista_sueldos)):
        if lista_sueldos[i] < 800000:
            cant_menores.append(i)
        elif lista_sueldos[i] >= 800000 and lista_sueldos[i] <=2000000:
             cant_medios.append(i)
        elif lista_sueldos[i] >= 2000000:
             cant_superiores.append(i)
        total = total+lista_sueldos[i]

    print(f"Sueldos menores a $800.000  TOTAL: {len(cant_menores)}")
    for i in range (len(cant_menores)):
        print("nombre \t sueldo")
        print(f"{lista_trabajadores[cant_menores[i]]}\t{lista_sueldos[cant_menores[i]]}")

    print(f"Sueldos entre $800.000 y $2.000.000  TOTAL: {len(cant_medios)}")
    for i in range (len(cant_medios)):
        print("nombre \t sueldo")
        print(f"{lista_trabajadores[cant_medios[i]]}\t{lista_sueldos[cant_medios[i]]}")

    print(f"Sueldos superiores a $2.000.000  TOTAL: {len(cant_superiores)}")
    for i in range (len(cant_superiores)):
        print("nombre \t sueldo")
        print(f"{lista_trabajadores[cant_superiores[i]]}\t{lista_sueldos[cant_superiores[i]]}")
        
    print(f"TOTAL SUELDOS:{total} ")

    

def Ver_estadisticas():
    global lista_sueldos
    print(f"el sueldo mas alto es: {min(lista_sueldos)}") 
    print(f"El sueldo mas bajo es: {max(lista_sueldos)}")
    print(f"el promedio es: {sum(lista_sueldos)/len(lista_sueldos)}")


    
def Reporte_Sueldos():
    global lista_sueldos
    global lista_trabajadores

    

    descuento_salud= 0.7
    decuento_AFP=0.12


while True:
    print("-"*30)
    print("***Bienvenido***")
    print("-"*30)
    print("1) Asignar sueldos aleatoreos.")
    print("2) Clasificar sueldos.")
    print("3) Ver estadísticas.")
    print("4) Reporte de sueldos.")
    print("5) Salir del programa.")
    
    opcion=int(input("Ingrese una opción: "))
    try:
        match opcion:
            case 1:
              Asignar_sueldos(lista_trabajadores)
            case 2:
              Clasificar_sueldos()
            case 3:
              Ver_estadisticas()
            case 4:
                Reporte_Sueldos()
            case 5:
                print("Finalizando programa...")
                print("Desarrollado por Jacqueline Contreras")
                print("Rut 19.913.367-5")
                break
            case _ :
                print("Error..opción no valida! ")
    except ValueError:
        print("Error, ingrese un numero!")


        
