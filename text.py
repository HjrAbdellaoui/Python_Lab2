print("=== ANALYSEUR DE TEXTE ===\n")

texte_original = input("Entrez un mot ou une phrase : ")

# Conservation de l'original pour comparaison
print(f"\nVous avez saisi : '{texte_original}'")

# 2. Transformations
longueur = len(texte_original)
texte_majuscules = texte_original.upper()
texte_minuscules = texte_original.lower()
texte_inverse = texte_original[::-1]

print("\n--- ANALYSE DU TEXTE ---")
print(f"Longueur : {longueur} caractères")
print(f"En majuscules : '{texte_majuscules}'")
print(f"En minuscules : '{texte_minuscules}'")
print(f"Inversé : '{texte_inverse}'")


print("\n--- VÉRIFICATION PALINDROME ---")
if texte_original == texte_inverse:
    print(f"'{texte_original}' est un palindrome !")
    print(f"   ('{texte_original}' = '{texte_inverse}')")
else:
    print(f"'{texte_original}' n'est pas un palindrome.")
    print(f" ('{texte_original}' <> '{texte_inverse}')")