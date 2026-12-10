
import random
import math

print("USN: 1WA24CS217")

def fitness(x, y):
    return (x - 3)**2 + (y - 5)**2 + 10

n = int(input("Enter number of nests: "))
iterations = 50
pa = 0.25

nests = [[random.uniform(0, 10),
          random.uniform(0, 10)] for _ in range(n)]

best = min(nests, key=lambda p: fitness(p[0], p[1]))

print("\nInitial Nests:", [[round(x, 2), round(y, 2)]
                            for x, y in nests])

for i in range(iterations):

    for j in range(n):

        x, y = nests[j]

        u = random.gauss(0, 1)
        v = random.gauss(0, 1)

        step = u / (abs(v) ** (1 / 1.5) + 0.001)

        new_x = x + 0.01 * step * (x - best[0])
        new_y = y + 0.01 * step * (y - best[1])

        new_x = max(0, min(10, new_x))
        new_y = max(0, min(10, new_y))

        new_nest = [new_x, new_y]

        k = random.randint(0, n - 1)

        if fitness(new_x, new_y) < fitness(nests[k][0], nests[k][1]):
            nests[k] = new_nest

    for j in range(n):
        if random.random() < pa:
            nests[j] = [random.uniform(0, 10),
                        random.uniform(0, 10)]

    current = min(nests, key=lambda p: fitness(p[0], p[1]))

    if fitness(current[0], current[1]) < fitness(best[0], best[1]):
        best = current.copy()

print("\nBest Design Variables:", [round(x, 4) for x in best])
print("Minimum Manufacturing Cost:", round(fitness(best[0], best[1]), 4))
