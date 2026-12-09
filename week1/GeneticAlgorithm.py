import random

def fitness(x):
    return x * x

population = [random.randint(0, 31) for _ in range(6)]

generations = int(input("Enter number of generations: "))

for g in range(generations):

    population.sort(key=fitness, reverse=True)

    new_population = population[:2]

    while len(new_population) < 6:

        p1 = random.choice(population[:3])
        p2 = random.choice(population[:3])

        child = (p1 + p2) // 2

        if random.random() < 0.1:
            child = random.randint(0, 31)

        new_population.append(child)

    population = new_population

best = max(population, key=fitness)
print("USN: 1WA24CS217")
print("Best solution:", best)
print("Best fitness:", fitness(best))
