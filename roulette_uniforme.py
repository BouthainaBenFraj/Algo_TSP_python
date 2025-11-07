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
        distance += math.sqrt((x2 - x1)**2 + (y2 - y1)**2)
    return distance


# 3. Population initiale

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
        fitness.append(1 / dist)  # plus la distance est petite, meilleur est l'individu
    return fitness


# 5. Sélection par roulette

def selection_roulette(population, fitness):
    somme = sum(fitness)
    probas = [f / somme for f in fitness]
    cumul = [sum(probas[:i+1]) for i in range(len(probas))]
    r = random.random()
    for i, seuil in enumerate(cumul):
        if r <= seuil:
            return population[i]
    return population[-1]

# 6. Croisement uniforme

def croisement_uniforme(parent1, parent2):
    n = len(parent1)
    masque = [random.randint(0, 1) for _ in range(n)]
    enfant1 = [None] * n
    enfant2 = [None] * n

    # Étape 1 : copie selon le masque
    for i in range(n):
        if masque[i] == 1:
            enfant1[i] = parent1[i]
            enfant2[i] = parent2[i]

    # Étape 2 : remplir les cases vides avec les villes manquantes
    def remplir(enfant, parent):
        manquantes = [v for v in parent if v not in enfant]
        for i in range(n):
            if enfant[i] is None:
                enfant[i] = manquantes.pop(0)
        return enfant

    enfant1 = remplir(enfant1, parent2)
    enfant2 = remplir(enfant2, parent1)

    return enfant1, enfant2


# 7. Mutation (échange)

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

        # Mise à jour du meilleur individu
        for individu in population:
            dist = distance_totale(individu)
            if dist < meilleure_distance:
                meilleure_distance = dist
                meilleur_individu = individu

        # Création de la nouvelle génération
        while len(nouvelle_population) < taille_pop:
            parent1 = selection_roulette(population, fitness)
            parent2 = selection_roulette(population, fitness)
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
plt.title("TSP — Algorithme génétique (Roulette + Croisement uniforme)")
plt.xlabel("X")
plt.ylabel("Y")
plt.grid(True)
plt.show()
