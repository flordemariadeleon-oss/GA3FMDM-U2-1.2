#FLOR DE MARIA DE LEON MONTES
#5TO COMPUTACION A
#Verifica uyna contraseña
import pyfiglet
titulo = pyfiglet.figlet_format("FLOR")
print(titulo)

contraseña = "contraseña"
password = input("Introduce la contraseña: ")
while password != contraseña:
    print("La contraseña no es correcta")
    password = input("Introduce la contraseña: ")
    print("La contraseña es correcta")