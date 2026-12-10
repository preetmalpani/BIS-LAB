
import random

print("USN: 1WA24CS217")

directions = ["North", "South", "East", "West"]

traffic = [400, 300, 200, 100]

cycle = 120
population_size = 10
generations = 50

def expression(genes):
    total = sum(genes)
    available = cycle - 40

    timings = [10 + (g / total) * available for g in genes]

    return timings

def fitness(genes):
    timings = expression(genes)

    waiting = 0

    for i in range(4):
        waiting += traffic[i] * ((cycle - timings[i]) ** 2) / (2 * cycle)

    return waiting / sum(traffic)

population = [[random.randint(1, 100) for _ in range(4)]
              for _ in range(population_size)]

print("\nInitial Population:")
for p in population:
    print(p)

for gen in range(generations):

    population.sort(key=fitness)

    new_population = population[:2]

    while len(new_population) < population_size:

        p1 = random.choice(population[:5])
        p2 = random.choice(population[:5])

        point = random.randint(1, 3)

        child = p1[:point] + p2[point:]

        for i in range(4):
            if random.random() < 0.1:
                child[i] = random.randint(1, 100)

        new_population.append(child)

    population = new_population

best = min(population, key=fitness)

timings = expression(best)

print("\nOptimal Signal Timings:")

for i in range(4):
    print(directions[i], ":", round(timings[i], 2), "seconds")

print("\nMinimum Average Waiting Time:", round(fitness(best), 2))
