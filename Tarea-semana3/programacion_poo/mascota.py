class Mascota:

    def __init__(self, nombre, especie, edad):
        self.nombre = nombre
        self.especie = especie
        self.edad = edad

    def mostrar_informacion(self):
        print(f"Nombre : {self.nombre}")
        print(f"Especie: {self.especie}")
        print(f"Edad   : {self.edad} anios")

    def hacer_sonido(self):
        sonidos = {
            "vaca": "Muu, muu!",
            "gallina": "Pio, pio!",
            "loro": "Hola, hola!"
        }
        print("Sonido:", sonidos.get(self.especie.lower(), "Sonido desconocido"))

if __name__ == "__main__":
    mascota1 = Mascota("Lola", "Vaca", 3)
    mascota2 = Mascota("Juana", "Gallina", 2)

    print("===== Objeto 1 =====")
    mascota1.mostrar_informacion()
    mascota1.hacer_sonido()

    print("\n===== Objeto 2 =====")
    mascota2.mostrar_informacion()
    mascota2.hacer_sonido()
