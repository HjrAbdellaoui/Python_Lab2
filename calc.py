print("=== MINI-CALCULATRICE ===\n")


try:
    nombre1 = float(input("Entrez le premier nombre : "))
    nombre2 = float(input("Entrez le deuxième nombre : "))
except ValueError:
    print("Erreur : Veuillez entrer des nombres valides !")
    exit()

# 2. Menu d'opérations
print("\n--- Opérations disponibles ---")
print("  + : Addition")
print("  - : Soustraction")
print("  * : Multiplication")
print("  / : Division")

operateur = input("\nChoisissez une opération : ").strip()

# 3. Calcul
resultat = None

if operateur == "+":
    resultat = nombre1 + nombre2
elif operateur == "-":
    resultat = nombre1 - nombre2
elif operateur == "*":
    resultat = nombre1 * nombre2
elif operateur == "/":
    if nombre2 == 0:
        print("Erreur : Division par zéro impossible !")
        exit()
    resultat = nombre1 / nombre2
else:
    # Opérateur invalide
    print(f"Erreur : L'opérateur '{operateur}' n'est pas valide !")
    print("   Veuillez choisir parmi : +, -, *, /")
    exit()

# 4. Affichage du résultat
print(f"\n✅ Résultat : {nombre1} {operateur} {nombre2} = {resultat}")