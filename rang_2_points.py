import random
import math
import matplotlib.pyplot as plt


# 1. Définition du problème TSP

villes = {
    'A': (0, 0),
    'B': (2, 3),
    'C': (5, 2),
    'D': (6, 6),
    'E': (8, 3),
    'F': (5, 8)
}



# 2. Calcul de la distance totale

def distance_totale(tournee):
    distance = 0
    for i in range(len(tournee)):
        x1, y1 = villes[tournee[i]]
        x2, y2 = villes[tournee[(i + 1) % len(tournee)]]
        distance += math.sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2)
    return distance



# 3. Génération de la population initiale

def generer_population(taille_pop):
    villes_list = list(villes.keys())
    population = []
    for _ in range(taille_pop):
        individu = villes_list[:]
        random.shuffle(individu)
        population.append(individu)
    return population



# 4. Évaluation de la population

def evaluer_population(population):
    fitness = []
    for individu in population:
        dist = distance_totale(individu)
        fitness.append(1 / dist)
    return fitness



# 5. Sélection par rang (Rank Selection)

def selection_par_rang(population, fitness):
    # Trier la population selon la fitness croissante
    rangs = sorted(zip(population, fitness), key=lambda x: x[1])
    n = len(rangs)

    # Attribuer les probabilités selon le rang
    probs = [i / sum(range(1, n + 1)) for i in range(1, n + 1)]
    cumul = [sum(probs[:i + 1]) for i in range(n)]

    # Roulette selon les rangs
    r = random.random()
    for i, seuil in enumerate(cumul):
        if r <= seuil:
            return rangs[i][0]
    return rangs[-1][0]



# 6. Croisement à deux points

def croisement_2_points(parent1, parent2):
    taille = len(parent1)
    p1, p2 = sorted(random.sample(range(taille), 2))

    # Copier le segment de parent1
    enfant1 = [None] * taille
    enfant1[p1:p2] = parent1[p1:p2]

    # Compléter avec les villes manquantes de parent2
    pos = p2
    for v in parent2:
        if v not in enfant1:
            if pos >= taille:
                pos = 0
            enfant1[pos] = v
            pos += 1

    # Même chose pour enfant2
    enfant2 = [None] * taille
    enfant2[p1:p2] = parent2[p1:p2]
    pos = p2
    for v in parent1:
        if v not in enfant2:
            if pos >= taille:
                pos = 0
            enfant2[pos] = v
            pos += 1

    return enfant1, enfant2


# 7. Mutation (échange de deux villes)

def mutation(individu, taux_mutation):
    individu = individu[:]
    if random.random() < taux_mutation:
        i, j = random.sample(range(len(individu)), 2)
        individu[i], individu[j] = individu[j], individu[i]
    return individu



# 8. Algorithme génétique principal

def algo_genetique(taille_pop=50, generations=200, taux_mutation=0.1):
    population = generer_population(taille_pop)
    meilleur_individu = None
    meilleure_distance = float('inf')
    historique = []

    for gen in range(generations):
        fitness = evaluer_population(population)
        nouvelle_population = []

        # Sauvegarde du meilleur individu
        for individu in population:
            dist = distance_totale(individu)
            if dist < meilleure_distance:
                meilleure_distance = dist
                meilleur_individu = individu

        # Création de la nouvelle génération
        while len(nouvelle_population) < taille_pop:
            parent1 = selection_par_rang(population, fitness)
            parent2 = selection_par_rang(population, fitness)
            enfant1, enfant2 = croisement_2_points(parent1, parent2)
            enfant1 = mutation(enfant1, taux_mutation)
            enfant2 = mutation(enfant2, taux_mutation)
            nouvelle_population.extend([enfant1, enfant2])

        population = nouvelle_population[:taille_pop]
        historique.append(meilleure_distance)

        if gen % 20 == 0 or gen == generations - 1:
            print(f"Génération {gen}: meilleure distance = {meilleure_distance:.2f}")

    return meilleur_individu, meilleure_distance, historique



# 9. Exécution du programme

best_path, best_distance, historique = algo_genetique()

print("\n Meilleure tournée trouvée :", " → ".join(best_path))
print(f" Distance totale minimale : {best_distance:.2f}")


# 10. Visualisation graphique

x = [villes[v][0] for v in best_path] + [villes[best_path[0]][0]]
y = [villes[v][1] for v in best_path] + [villes[best_path[0]][1]]
plt.figure(figsize=(6, 5))
plt.plot(x, y, marker='o')
for v in villes:
    plt.text(villes[v][0] + 0.1, villes[v][1] + 0.1, v, fontsize=12)
plt.title("TSP — Algorithme génétique (Sélection par Rang + Croisement à 2 points)")
plt.xlabel("X")
plt.ylabel("Y")
plt.grid(True)
plt.show()