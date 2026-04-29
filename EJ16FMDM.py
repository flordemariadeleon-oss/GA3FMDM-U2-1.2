#FLOR DE MARIA DE LEON MONTES
#5TO COMPUTACION A
#Ordena palablas
import pyfiglet
titulo = pyfiglet.figlet_format("FLOR")
print(titulo)
palabra = input("Introduce una palabra: ")

for i in range(len(palabra) - 1, -1, -1):
    print(palabra[i])