
import random

print("USN: 1WA24CS217")

def fitness(x):
    return x * x

n = int(input("Enter number of particles: "))
iterations = int(input("Enter number of iterations: "))

w = 0.5
c1 = 1.5
c2 = 1.5

particles = [random.uniform(-10, 10) for _ in range(n)]
velocity = [random.uniform(-1, 1) for _ in range(n)]

pbest = particles.copy()
gbest = min(particles, key=fitness)

print("\nInitial Positions:", [round(x, 2) for x in particles])
print("Initial Velocities:", [round(v, 2) for v in velocity])

for i in range(iterations):

    for j in range(n):

        velocity[j] = (w * velocity[j] +
                       c1 * random.random() * (pbest[j] - particles[j]) +
                       c2 * random.random() * (gbest - particles[j]))

        particles[j] += velocity[j]

        if fitness(particles[j]) < fitness(pbest[j]):
            pbest[j] = particles[j]

        if fitness(particles[j]) < fitness(gbest):
            gbest = particles[j]

    print("Iteration", i + 1, "Best:", round(gbest, 4))

print("\nBest Solution:", round(gbest, 4))
print("Minimum Fitness:", round(fitness(gbest), 4))
