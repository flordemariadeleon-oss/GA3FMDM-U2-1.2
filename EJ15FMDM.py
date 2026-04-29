#FLOR DE MARIA DE LEON MONTES
#5TO COMPUTACION A
#Verifica si el numero es primo o no
import pyfiglet
titulo = pyfiglet.figlet_format("FLOR")
print(titulo)
n = int(input("Introduce un número entero positivo mayor que 2: "))
i = 2
while n <= 2:
    n = int(input("Introduce un número entero positivo mayor que 2: "))
while n % i != 0:
    i += 1
if i == n:
    print(str(n) + " es primo")
else:
    print(str(n) + " no es primo")