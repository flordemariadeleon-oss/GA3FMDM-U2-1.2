#FLOR DE MARIA DE LEON MONTES
#5TO COMPUTACION A
#Registro de asistencia

print("-----Registro de Asistencia------")
total_empleados = int (input("Ingrese el numero de empleados registrar"))

contador = 0

asistentes = []

while contador < total_empleados:
   nombreS = input(f"Ingrese el nombre del empleado #{contador + 1}: ")
   asistentes.append(nombreS)
   print (f"{nombreS} ha sido registrado.")
   contador += 1

print("Listado completo:")

for persona in asistentes:
    print("- "  + persona)
