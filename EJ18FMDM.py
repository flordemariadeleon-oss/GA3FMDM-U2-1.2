#FLOR DE MARIA DE LEON MONTES
#5TO COMPUTACION A
#muestra el eco de lo que el usuario introduzcas
import pyfiglet
titulo = pyfiglet.figlet_format("FLOR")
print(titulo)

while True:
    texto = input("Escribe algo: ")
    print("Si desea salir escriba la palabra salir")
    if texto.lower() == "salir":
        print("Programa terminado.")
        break

    print("Eco:", texto)