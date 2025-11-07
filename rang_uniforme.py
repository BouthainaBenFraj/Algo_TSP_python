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



# 2. Distance totale d'une tournée

def distance_totale(tournee):
    distance = 0
    for i in range(len(tournee)):
        x1, y1 = villes[tournee[i]]
        x2, y2 = villes[tournee[(i + 1) % len(tournee)]]
        distance += math.sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2)
    return distance



# 3. Génération population initiale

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



# 5. Sélection par rang uniforme

def selection_par_rang_uniforme(population, fitness):
    # Trier selon la fitness croissante
    rangs = sorted(zip(population, fitness), key=lambda x: x[1])
    n = len(rangs)

    # Probabilité linéaire uniforme (meilleurs ont un léger avantage)
    probs = [1 + i for i in range(n)]  # rang 1 → prob plus basse
    total = sum(probs)
    probs = [p / total for p in probs]

    # Roulette selon ces probabilités
    cumul = [sum(probs[:i + 1]) for i in range(n)]
    r = random.random()
    for i, seuil in enumerate(cumul):
        if r <= seuil:
            return rangs[i][0]
    return rangs[-1][0]



# 6. Croisement uniforme (Uniform Crossover)

def croisement_uniforme(parent1, parent2):
    taille = len(parent1)
    enfant1, enfant2 = [None] * taille, [None] * taille

    masque = [random.randint(0, 1) for _ in range(taille)]  # 0 ou 1 pour chaque position

    # Appliquer le masque
    for i in range(taille):
        if masque[i] == 1:
            enfant1[i] = parent1[i]
            enfant2[i] = parent2[i]
        else:
            enfant1[i] = parent2[i]
            enfant2[i] = parent1[i]

    # Corriger les duplications (TSP = permutation)
    def corriger(enfant):
        manque = [v for v in villes.keys() if v not in enfant]
        doublons = [v for v in enfant if enfant.count(v) > 1]
        for i in range(taille):
            if enfant.count(enfant[i]) > 1:
                enfant[i] = manque.pop(0)
        return enfant

    enfant1 = corriger(enfant1)
    enfant2 = corriger(enfant2)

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

        # Meilleur individu
        for individu in population:
            dist = distance_totale(individu)
            if dist < meilleure_distance:
                meilleure_distance = dist
                meilleur_individu = individu

        # Nouvelle génération
        while len(nouvelle_population) < taille_pop:
            parent1 = selection_par_rang_uniforme(population, fitness)
            parent2 = selection_par_rang_uniforme(population, fitness)
            enfant1, enfant2 = croisement_uniforme(parent1, parent2)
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
plt.title("TSP — Sélection par Rang Uniforme + Croisement Uniforme")
plt.xlabel("X")
plt.ylabel("Y")
plt.grid(True)
plt.show()
