import random


# --- Calcul de la distance totale d'une solution ---
def calculer_distance_totale(solution, matrice_distances):
    distance_totale = 0
    for i in range(len(solution) - 1):
        distance_totale += matrice_distances[solution[i]][solution[i + 1]]
    distance_totale += matrice_distances[solution[-1]][solution[0]]  # retour à la ville de départ
    return distance_totale


# --- Générer une population initiale ---
def generer_population_initiale(taille_population, nombre_villes):
    population = []
    for _ in range(taille_population):
        individu = list(range(nombre_villes))
        random.shuffle(individu)
        population.append(individu)
    return population


# --- Sélection roulette ---
def selection_roulette(population, fitness):
    total_fitness = sum(fitness)
    selection = random.uniform(0, total_fitness)
    somme = 0
    for individu, fit in zip(population, fitness):
        somme += fit
        if somme >= selection:
            return individu
    return population[-1]


# --- Croisement (Order Crossover - OX) ---
def croisement(parent1, parent2):
    n = len(parent1)
    debut, fin = sorted(random.sample(range(n), 2))
    enfant = [None] * n
    enfant[debut:fin] = parent1[debut:fin]

    pos = fin
    for ville in parent2:
        if ville not in enfant:
            if pos >= n:
                pos = 0
            enfant[pos] = ville
            pos += 1
    return enfant


# --- Mutation (inversion de deux villes) ---
def mutation(individu, taux_mutation):
    if random.random() < taux_mutation:
        i, j = random.sample(range(len(individu)), 2)
        individu[i], individu[j] = individu[j], individu[i]
    return individu


# --- Algorithme génétique ---
def algorithme_genetique(matrice_distances, taille_population=50, generations=300, taux_croisement=0.8,
                         taux_mutation=0.1):
    nombre_villes = len(matrice_distances)
    population = generer_population_initiale(taille_population, nombre_villes)

    meilleure_solution = None
    meilleure_distance = float('inf')

    for generation in range(generations):
        # Évaluation (fitness = inverse de la distance)
        distances = [calculer_distance_totale(individu, matrice_distances) for individu in population]
        fitness = [1 / d for d in distances]

        # Mise à jour du meilleur individu
        meilleur_index = distances.index(min(distances))
        if distances[meilleur_index] < meilleure_distance:
            meilleure_solution = population[meilleur_index][:]
            meilleure_distance = distances[meilleur_index]

        nouvelle_population = []

        # Création de la nouvelle génération
        while len(nouvelle_population) < taille_population:
            parent1 = selection_roulette(population, fitness)
            parent2 = selection_roulette(population, fitness)

            if random.random() < taux_croisement:
                enfant = croisement(parent1, parent2)
            else:
                enfant = parent1[:]

            enfant = mutation(enfant, taux_mutation)
            nouvelle_population.append(enfant)

        population = nouvelle_population

        # Affichage facultatif du progrès
        if generation % 50 == 0 or generation == generations - 1:
            print(f"Generation {generation} | Meilleure distance actuelle: {meilleure_distance:.2f}")

    return meilleure_solution, meilleure_distance


# --- Exemple de matrice de distances ---
matrice_distances = [
    [0, 2, 7, 15, 2, 5, 7, 6, 5],
    [2, 0, 4, 3, 7, 15, 8, 2, 1],
    [7, 10, 0, 4, 3, 4, 7, 5, 3],
    [7, 4, 2, 0, 15, 7, 5, 4, 1],
    [7, 10, 4, 2, 0, 7, 3, 2, 7]
]

# --- Paramètres de l'AG ---
taille_population = 100
generations = 300
taux_croisement = 0.8
taux_mutation = 0.1

# --- Exécution ---
meilleure_solution, meilleure_distance = algorithme_genetique(
    matrice_distances,
    taille_population,
    generations,
    taux_croisement,
    taux_mutation
)

print("\n Meilleure solution trouvée (Algorithme génétique):", meilleure_solution)
print(" Distance minimale:", meilleure_distance)
