import random
# Génère une liste de 10 entiers aléatoires entre 1 et 200
massiv = [random.randint(1, 200) for _ in range(10)]
print("Avant :", massiv)
# Tri par insertion (сортировка вставками)
for j in range(1, len(massiv)):
    v = massiv[j]
    i = j - 1  
    # Parcourt la partie triée vers la gauche (i >= 0 inclut le premier élément)
    while i >= 0 and massiv[i] > v:
        massiv[i + 1] = massiv[i]
        i -= 1   
    # Insère l'élément de référence à sa position finale
    massiv[i + 1] = v
print("Après :", massiv)
