print("=== CONVERTISSEUR DE TEMPÉRATURES ===\n")

# Menu
print("--- Choisissez le type de conversion ---")
print("  1 : Celsius → Fahrenheit et Kelvin")
print("  2 : Fahrenheit → Celsius et Kelvin")
print("  3 : Kelvin → Celsius et Fahrenheit")

choix = input("\nVotre choix (1, 2 ou 3) : ").strip()

# Conversion
if choix == "1":
    try:
        celsius = float(input("\nEntrez la température en Celsius : "))
    except ValueError:
        print("Erreur : Veuillez entrer un nombre valide !")
        exit()

    fahrenheit = celsius * 9 / 5 + 32
    kelvin = celsius + 273.15

    print(f"\nRésultat : {celsius}°C = {fahrenheit}°F = {kelvin}K")

elif choix == "2":
    try:
        fahrenheit = float(input("\nEntrez la température en Fahrenheit : "))
    except ValueError:
        print("Erreur : Veuillez entrer un nombre valide !")
        exit()

    celsius = (fahrenheit - 32) * 5 / 9
    kelvin = celsius + 273.15

    print(f"\nRésultat : {fahrenheit}°F = {celsius}°C = {kelvin}K")

elif choix == "3":
    try:
        kelvin = float(input("\nEntrez la température en Kelvin : "))
    except ValueError:
        print("Erreur : Veuillez entrer un nombre valide !")
        exit()


    celsius = kelvin - 273.15
    fahrenheit = celsius * 9 / 5 + 32

    print(f"\nRésultat : {kelvin}K = {celsius}°C = {fahrenheit}°F")

else:
    print("Erreur : Choix invalide ! Veuillez choisir 1, 2 ou 3.")
    exit()