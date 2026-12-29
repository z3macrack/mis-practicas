def calcular_total():
    total = 0 
    with open("gastos.txt", "r") as archivo:
        for linea in archivo: 
            partes = linea.split()
            precio = int(partes[1])
            total = total + precio 
    return total

def agregar_gastos(gastos):
    with open("gastos.txt", "a") as archivo:
        archivo.write(gastos + "\n")
    

opcion = input("1. Añadir gasto  2. Ver Total  3.Salir: ")
while opcion != "3":
    if opcion == "1":
        gasto = input("¿Que compraste y cuanto costo?: ")
        agregar_gastos (gasto)
    elif opcion == "2":
             print("Total gastado: ", calcular_total())
    else:
             print("Opcion no valida")
    opcion = input("1. Añadir gasto  2. Ver Total  3.Salir: ")

print("Adios")
