#FLOR DE MARIA DE LEON MONTES
#5TO COMPUTACION A
#Triángulo rectángulo como el de más abajo
import pyfiglet
titulo = pyfiglet.figlet_format("FLOR")
print(titulo)
data = int(input("Ingrese un numero entero: "))
lista = []
for i in range(data):
    if i % 2 != 0:
        lista.append(i)
        print(lista[::-1])