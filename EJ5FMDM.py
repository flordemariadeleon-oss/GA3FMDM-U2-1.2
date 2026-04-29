#FLOR DE MARIA DE LEON MONTES
#5TO COMPUTACION A
#Puestos por departamento(anidado)
print("-----Puestos por departamento (anidado)-----")
departamentos = int(input("¿Cuantos departamentos hay?: "))
nombres_departamentos = []
todos_los_puestos = []

for i in range(departamentos):
    nombre = input(f"Nombre del departamento #{i + 1}: ")
    nombres_departamentos.append(nombre)

    puestos = int(input(f"¿Cuantos puestos tiene {nombre}?: "))

    lista_puestos = []
    print(f"\nPuestos en {nombre}:")

    for j in range(puestos):
        puesto = input(f"  Ingrese el puesto #{j + 1}: ")
        lista_puestos.append(puesto)

    todos_los_puestos.append(lista_puestos)

print("\nResumen:")
for i in range(departamentos):
    print(f"\nDepartamento: {nombres_departamentos[i]}")
    for puesto in todos_los_puestos[i]:
        print(f" - {puesto}")