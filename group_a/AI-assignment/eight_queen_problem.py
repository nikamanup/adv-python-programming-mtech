
import random

N = 8
POPULATION_SIZE = 100
MUTATION_RATE = 0.1
MAX_GENERATIONS = 1000

# Generate a random chromosome
def create_chromosome():
    return random.sample(range(N), N)

# Calculate fitness
def fitness(chromosome):
    conflicts = 0

    for i in range(N):
        for j in range(i + 1, N):

            # Check diagonal attack
            if abs(chromosome[i] - chromosome[j]) == abs(i - j):
                conflicts += 1

    return 28 - conflicts


# Select parent using tournament selection
def selection(population):
    candidates = random.sample(population, 5)
    return max(candidates, key=fitness)

# Perform crossover
def crossover(parent1, parent2):
    point = random.randint(1, N - 2)

    child = parent1[:point]
    child += [gene for gene in parent2 if gene not in child]

    return child

# Perform mutation by swapping two positions
def mutation(chromosome):
    chromosome = chromosome[:]

    if random.random() < MUTATION_RATE:
        i, j = random.sample(range(N), 2)
        chromosome[i], chromosome[j] = (
            chromosome[j], chromosome[i]
        )

    return chromosome

# Display chessboard
def display_board(solution):
    for row in range(N):
        line = ""

        for col in range(N):
            if solution[col] == row:
                line += " Q "
            else:
                line += " . "

        print(line)

# Genetic Algorithm
def genetic_algorithm():
    population = [
        create_chromosome()
        for _ in range(POPULATION_SIZE)
    ]

    for generation in range(MAX_GENERATIONS):

        # Find best chromosome
        best = max(population, key=fitness)
        best_fitness = fitness(best)

        print(
            f"Generation: {generation}, "
            f"Fitness: {best_fitness}"
        )
        # Check termination condition
        if best_fitness == 28:
            print("\nSolution Found!")
            print("Chromosome:", best)
            print("Fitness:", best_fitness)
            display_board(best)
            return best

        # Create next generation
        new_population = [best]  # Elitism

        while len(new_population) < POPULATION_SIZE:
            parent1 = selection(population)
            parent2 = selection(population)
            child = crossover(parent1, parent2)
            child = mutation(child)
            new_population.append(child)

        population = new_population

    print("No solution found within generation limit.")
    return None


# Execute
if __name__ == "__main__":
    genetic_algorithm()
