from mascota import Mascota

if __name__ == "__main__":

    # Objeto 1
    mascota1 = Mascota(nombre="Lola", especie="Vaca", edad=3)

    # Objeto 2
    mascota2 = Mascota(nombre="Juana", especie="Gallina", edad=2)

    print("===== Objeto 1: Lola =====")
    mascota1.mostrar_informacion()
    mascota1.hacer_sonido()

    print("\n===== Objeto 2: Juana =====")
    mascota2.mostrar_informacion()
    mascota2.hacer_sonido()
