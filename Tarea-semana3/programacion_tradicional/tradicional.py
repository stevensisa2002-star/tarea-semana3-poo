def registrar_mascota():
    print("==== REGISTRAR MASCOTA =====")
    nombre = input("Ingrese el nombre de la mascota: ")
    especie = input("Ingrese la especie de la mascota: ")
    edad = input("Ingrese la edad de la mascota: ")
    return nombre, especie, edad

def mostrar_mascota(numero, nombre, especie, edad):
    print(f"\n==== INFORMACIÓN DE LA MASCOTA {numero} ====")
    print(f"Nombre : {nombre}")
    print(f"Especie: {especie}")
    print(f"Edad   : {edad} años")
    print("-" * 35)

print("SISTEMA DE GESTIÓN DE MASCOTAS")
print("--- Programación Tradicional ---\n")

nombre1, especie1, edad1 = registrar_mascota()
mostrar_mascota(1, nombre1, especie1, edad1)

nombre2, especie2, edad2 = registrar_mascota()
mostrar_mascota(2, nombre2, especie2, edad2)
