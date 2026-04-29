#FLOR DE MARIA DE LEON MONTES
#5TO COMPUTACION A
#Carga de servidores(anidado)

print("-----Carga de servidores-----")
servidores = int(input("¿Cuantos servidores desea simular?: "))

procesos = int(input("¿Cuantos procesos por servidor?: "))

for i in range(1, servidores + 1):
    print(f"Servidor #{i}: ")

    for j in range(1, procesos  + 1):
        print(f"Cargando proceso {j}... ")