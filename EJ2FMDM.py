#FLOR DE MARIA DE LEON MONTES
#5TO COMPUTACION A
#Registro de Tareas


print("-----Registro de tareas------")

cantidad = int(input("Cuantas tareas deseas ingresar?: "))
tareas = []

for i in range(cantidad):
    tarea = input(f"Ingrese la tarea #{i + 1}: ")
    tareas.append(tarea)

print("Tareas registradas: ")

for i in range(len(tareas)):
    print(f" Tarea { i + 1 }: {tareas[i]}")

