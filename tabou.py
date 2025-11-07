import random
import math


# Données du TSP (distances)

villes = ["A", "B", "C", "D", "E"]
distances = [
    [0, 10, 15, 20, 10],
    [10, 0, 35, 25, 20],
    [15, 35, 0, 30, 25],
    [20, 25, 30, 0, 15],
    [10, 20, 25, 15, 0]
]


# Fonction de coût

def cout(trajet):
    total = 0
    for i in range(len(trajet) - 1):
        total += distances[trajet[i]][trajet[i + 1]]
    total += distances[trajet[-1]][trajet[0]]  # retour à la ville de départ
    return total


# Génération de voisins

def generer_voisins(solution):
    voisins = []
    for i in range(len(solution)):
        for j in range(i + 1, len(solution)):
            voisin = solution[:]
            voisin[i], voisin[j] = voisin[j], voisin[i]
            voisins.append((voisin, (i, j)))  # on garde le mouvement
    return voisins


# Recherche tabou

def recherche_tabou(taille_tabou=5, max_iterations=100):
    # Solution initiale aléatoire
    solution_courante = list(range(len(villes)))
    random.shuffle(solution_courante)
    meilleure_solution = solution_courante[:]
    meilleur_cout = cout(solution_courante)
    liste_tabou = []

    print("Solution initiale :", [villes[i] for i in solution_courante], "→ coût =", meilleur_cout)

    for iteration in range(max_iterations):
        voisins = generer_voisins(solution_courante)
        meilleur_voisin = None
        meilleur_voisin_cout = math.inf
        meilleur_move = None

        for voisin, move in voisins:
            if move not in liste_tabou:
                c = cout(voisin)
                if c < meilleur_voisin_cout:
                    meilleur_voisin = voisin
                    meilleur_voisin_cout = c
                    meilleur_move = move

        if meilleur_voisin is None:
            break

        # Mise à jour de la solution courante
        solution_courante = meilleur_voisin
        liste_tabou.append(meilleur_move)

        if len(liste_tabou) > taille_tabou:
            liste_tabou.pop(0)

        # Mise à jour du meilleur global
        if meilleur_voisin_cout < meilleur_cout:
            meilleure_solution = meilleur_voisin[:]
            meilleur_cout = meilleur_voisin_cout

        print(f"Iteration {iteration+1:02d} : {[villes[i] for i in solution_courante]} → coût = {meilleur_voisin_cout}")

    print("\n Meilleure solution trouvée :", [villes[i] for i in meilleure_solution])
    print(" Coût total :", meilleur_cout)


# Exécution

recherche_tabou()

