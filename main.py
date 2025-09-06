pokemones = {
            "eevee":"un pokemon tipo normal",
            "vaporeon":"una evolucion de eevee, tipo agua",
            "flareon":"una evolucion de eevee, tipo fuego",
            "jolteon":"una evolucion de eevee, tipo electrico"
}

palabra = input("digite el nombre de tu pokemon: ")

palabra = palabra.lower()

if palabra in pokemones.keys():
    print(pokemones[palabra])
else:
    print("ese pokemon no esta")
