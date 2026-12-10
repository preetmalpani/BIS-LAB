
import random
import math

print("USN: 1WA24CS217")

cities = {
    "A": (0, 0),
    "B": (2, 5),
    "C": (5, 2),
    "D": (6, 6),
    "E": (8, 3),
    "F": (1, 8),
    "G": (9, 7),
    "H": (4, 9)
}

n = len(cities)
ants = int(input("Enter number of ants: "))
iterations = 50

alpha = 1
beta = 2
rho = 0.5

names = list(cities.keys())

dist = [[0] * n for _ in range(n)]

for i in range(n):
    for j in range(n):
        x1, y1 = cities[names[i]]
        x2, y2 = cities[names[j]]
        dist[i][j] = math.sqrt((x1-x2)**2 + (y1-y2)**2)

pheromone = [[1.0] * n for _ in range(n)]

best_route = None
best_distance = float('inf')

for it in range(iterations):

    all_routes = []

    for ant in range(ants):

        route = [random.randint(0, n-1)]

        while len(route) < n:

            current = route[-1]
            unvisited = [i for i in range(n) if i not in route]

            weights = []

            for city in unvisited:
                weight = (pheromone[current][city] ** alpha) * \
                         ((1 / (dist[current][city] + 0.01)) ** beta)
                weights.append(weight)

            next_city = random.choices(unvisited, weights=weights)[0]
            route.append(next_city)

        route.append(route[0])

        total = sum(dist[route[i]][route[i+1]] for i in range(n))

        all_routes.append((route, total))

        if total < best_distance:
            best_distance = total
            best_route = route.copy()

    for i in range(n):
        for j in range(n):
            pheromone[i][j] *= (1 - rho)

    for route, total in all_routes:
        for i in range(n):
            a = route[i]
            b = route[i+1]
            pheromone[a][b] += 1 / total
            pheromone[b][a] += 1 / total

print("\nBest Delivery Route:")
print(" -> ".join(names[i] for i in best_route))
print("Shortest Distance:", round(best_distance, 2))
