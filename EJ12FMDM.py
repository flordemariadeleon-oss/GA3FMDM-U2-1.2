#FLOR DE MARIA DE LEON MONTES
#5TO COMPUTACION A
#Tabla de multiplicar
import pyfiglet
titulo = pyfiglet.figlet_format("FLOR")
print(titulo)
numero_tabla = 7
for multiplicador in range(1, 10 + 1):
    print(f"{numero_tabla} x {multiplicador} = {numero_tabla * multiplicador}")
