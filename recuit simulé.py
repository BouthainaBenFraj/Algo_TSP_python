import random
import math


#  Calcul de la distance totale d'une solution
def calculer_distance_totale(solution, matrice_distances):
    distance_totale = 0
    for i in range(len(solution) - 1):
        distance_totale += matrice_distances[solution[i]][solution[i + 1]]
    distance_totale += matrice_distances[solution[-1]][solution[0]]  # retour à la ville de départ
    return distance_totale


#Générer un voisin en échangeant deux villes
def generer_voisin(solution):
    voisin = solution[:]
    i, j = random.sample(range(len(solution)), 2)
    voisin[i], voisin[j] = voisin[j], voisin[i]
    return voisin


# Algorithme du recuit simulé
def recuit_simule(matrice_distances, temperature_initiale, taux_refroidissement, iterations_par_temperature):
    nombre_villes = len(matrice_distances)

    # Solution initiale aléatoire
    solution_actuelle = list(range(nombre_villes))
    random.shuffle(solution_actuelle)
    meilleure_solution = solution_actuelle[:]

    distance_actuelle = calculer_distance_totale(solution_actuelle, matrice_distances)
    meilleure_distance = distance_actuelle

    temperature = temperature_initiale

    # Boucle principale
    while temperature > 1e-3:
        for _ in range(iterations_par_temperature):
            voisin = generer_voisin(solution_actuelle)
            distance_voisin = calculer_distance_totale(voisin, matrice_distances)

            delta = distance_voisin - distance_actuelle

            # Accepter le voisin si meilleur, ou avec probabilité exp(-delta/T)
            if delta < 0 or random.random() < math.exp(-delta / temperature):
                solution_actuelle = voisin[:]
                distance_actuelle = distance_voisin

                if distance_actuelle < meilleure_distance:
                    meilleure_solution = solution_actuelle[:]
                    meilleure_distance = distance_actuelle

        # Refroidissement
        temperature *= taux_refroidissement

    return meilleure_solution, meilleure_distance


#  Exemple de matrice de distances
matrice_distances = [
    [0, 2, 7, 15, 2, 5, 7, 6, 5],
    [2, 0, 4, 3, 7, 15, 8, 2, 1],
    [7, 10, 0, 4, 3, 4, 7, 5, 3],
    [7, 4, 2, 0, 15, 7, 5, 4, 1],
    [7, 10, 4, 2, 0, 7, 3, 2, 7]
]

#  Paramètres du recuit simulé
temperature_initiale = 1000
taux_refroidissement = 0.98
iterations_par_temperature = 100

#  Exécution
meilleure_solution, meilleure_distance = recuit_simule(
    matrice_distances,
    temperature_initiale,
    taux_refroidissement,
    iterations_par_temperature
)

print(" Meilleure solution trouvée (Recuit simulé):", meilleure_solution)
print(" Distance minimale:", meilleure_distance)
