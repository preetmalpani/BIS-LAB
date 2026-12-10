
print("USN: 1WA24CS217")

n = 4
target = 40
available_water = 100
iterations = 5

moisture = [20, 30, 40, 25]
requirement = [40, 30, 40, 35]

irrigation = [0] * n

print("\nInitial Soil Moisture:", moisture)

for t in range(iterations):

    new_irrigation = []

    for i in range(n):

        neighbors = [moisture[j] for j in range(n) if j != i]

        avg = sum(neighbors) / len(neighbors)

        deficit = max(0, target - moisture[i])

        water = requirement[i] * deficit / target

        new_irrigation.append(water)

    irrigation = new_irrigation

    total = sum(irrigation)

    if total > available_water:
        irrigation = [x * available_water / total for x in irrigation]

    for i in range(n):
        benefit = 100 if irrigation[i] > 0 else 100
        fitness = benefit - 0.1 * irrigation[i]

print("\nNeighboring Moisture:")
for i in range(n):
    avg = sum(moisture[j] for j in range(n) if j != i) / (n - 1)
    print("C" + str(i + 1), ":", round(avg, 2), "%")

print("\nFitness Values:")
for i in range(n):
    fitness = 100 - 0.1 * irrigation[i]
    print("C" + str(i + 1), ":", round(fitness, 2))

print("\nFinal Irrigation Allocation:")
for i in range(n):
    print("C" + str(i + 1), ":", round(irrigation[i], 3), "mm")

print("Total Water Used:", round(sum(irrigation), 3), "mm")
print("Available Water:", available_water, "mm")

if sum(irrigation) <= available_water:
    print("Water Constraint Satisfied")
else:
    print("Water Constraint Not Satisfied")
