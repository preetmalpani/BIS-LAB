
import random

print("USN: 1WA24CS217")

def fitness(pos):
    g1, g2 = pos
    w1 = (120 - g1) ** 2 / 240
    w2 = (120 - g2) ** 2 / 240
    return (600 * w1 + 400 * w2) / 1000

def repair(pos):
    x = max(0, pos[0])
    y = max(0, pos[1])

    if x + y == 0:
        x = y = 1

    g1 = 10 + 100 * x / (x + y)
    g2 = 120 - g1

    return [g1, g2]

n = int(input("Enter number of wolves: "))
iterations = 50

wolves = [[random.uniform(10, 110),
           random.uniform(10, 110)] for _ in range(n)]

wolves = [repair(w) for w in wolves]

print("\nInitial Wolf Positions:")
for w in wolves:
    print([round(x, 2) for x in w])

for t in range(iterations):

    wolves.sort(key=fitness)

    alpha = wolves[0].copy()
    beta = wolves[1].copy() if n > 1 else alpha.copy()
    delta = wolves[2].copy() if n > 2 else beta.copy()

    a = 2 - 2 * t / iterations
    new_wolves = []

    for wolf in wolves:
        new_pos = []

        for j in range(2):
            X = []

            for leader in [alpha, beta, delta]:
                r1 = random.random()
                r2 = random.random()

                A = 2 * a * r1 - a
                C = 2 * r2

                D = abs(C * leader[j] - wolf[j])
                X.append(leader[j] - A * D)

            new_pos.append(sum(X) / 3)

        new_wolves.append(repair(new_pos))

    wolves = new_wolves

best = min(wolves, key=fitness)

print("\nOptimal Green Timings:")
print("North-South:", round(best[0], 2), "seconds")
print("East-West:", round(best[1], 2), "seconds")
print("Minimum Average Waiting Time:", round(fitness(best), 2))
