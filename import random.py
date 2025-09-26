import random

# ----- CLASES -----
class Entrenador:
    def __init__(self, nombre):
        self.nombre = nombre

class Pokemon:
    def __init__(self, nombre):
        self.nombre = nombre
        self.max_ataque = random.randint(20, 100)
        self.vida_max = random.randint(150, 400)
        self.vida_actual = self.vida_max

    def recuperar(self):
        self.vida_actual = self.vida_max

# ----- VARIABLES GLOBALES -----
entrenador1 = None
pokemon1 = None
entrenador2 = None
pokemon2 = None
ganadas = 0
perdidas = 0

# ----- FUNCIONES -----
def crearEntrenadorPokemon(num):
    global entrenador1, pokemon1, entrenador2, pokemon2

    if num == 1:
        nombre_entrenador = input("Ingrese su nombre: ")
        nombre_pokemon = input("Ingrese el nombre de su Pokémon: ")
        entrenador1 = Entrenador(nombre_entrenador)
        pokemon1 = Pokemon(nombre_pokemon)
        print(">> Su Pokémon ha sido creado con éxito.")
    else:
        nombre_entrenador = input("Ingrese el nombre del entrenador rival: ")
        nombre_pokemon = input("Ingrese el nombre del Pokémon rival: ")
        entrenador2 = Entrenador(nombre_entrenador)
        pokemon2 = Pokemon(nombre_pokemon)
        print(">> El Pokémon rival ha sido creado con éxito.")
        print("Nombre:", pokemon2.nombre)
        print("Máximo Ataque:", pokemon2.max_ataque)
        print("Vida Máxima:", pokemon2.vida_max)

def valorDeAtaque(num):
    if num == 1:
        return random.randint(0, pokemon1.max_ataque)
    else:
        return random.randint(0, pokemon2.max_ataque)

def defender(num, ataque):
    dado = random.randint(1, 6)
    if dado == 6:
        ataque = 0  # Se anula el ataque

    if num == 1:
        pokemon1.vida_actual -= ataque
        return pokemon1.vida_actual
    else:
        pokemon2.vida_actual -= ataque
        return pokemon2.vida_actual

# ----- PROGRAMA PRINCIPAL -----
crearEntrenadorPokemon(1)  # Crear entrenador y Pokémon del jugador

while True:
    print("\n--- MENÚ ---")
    print("P - Pelear")
    print("F - Finalizar")
    opcion = input("Elija una opción: ").upper()

    if opcion == "P":
        crearEntrenadorPokemon(2)
        pokemon1.recuperar()
        pokemon2.recuperar()

        turno = 1
        while pokemon1.vida_actual > 0 and pokemon2.vida_actual > 0:
            if turno == 1:
                ataque = valorDeAtaque(1)
                vida_restante = defender(2, ataque)
                print(f"{pokemon1.nombre} ataca con {ataque}. Vida de {pokemon2.nombre}: {vida_restante}")
                turno = 2
            else:
                ataque = valorDeAtaque(2)
                vida_restante = defender(1, ataque)
                print(f"{pokemon2.nombre} ataca con {ataque}. Vida de {pokemon1.nombre}: {vida_restante}")
                turno = 1

        if pokemon1.vida_actual > 0:
            print(f"\n¡{entrenador1.nombre} y {pokemon1.nombre} GANARON!")
            ganadas += 1
        else:
            print(f"\n¡{entrenador2.nombre} y {pokemon2.nombre} GANARON!")
            perdidas += 1

    elif opcion == "F":
        print("\n--- ESTADÍSTICAS FINALES ---")
        print("Entrenador:", entrenador1.nombre)
        print("Pokémon:", pokemon1.nombre)
        print("Máx. Ataque:", pokemon1.max_ataque)
        print("Vida Máx.:", pokemon1.vida_max)
        print("Encuentros ganados:", ganadas)
        print("Encuentros perdidos:", perdidas)
        break

    else:
        print("Opción inválida.")
