def calcular_total():
    total = 0
    with open("gastos.txt", "r") as archivo: 
        for linea in archivo: 
            partes= linea.split()
            precio = int(partes[1])
            total = total + precio
    return total

def agregar_gastos(gastos):
    with open ("gastos.txt", "a") as archivo: 
        archivo.write(gastos + "\n")
agregar_gastos("cafe 2000")

print("Total gastado: ", calcular_total())