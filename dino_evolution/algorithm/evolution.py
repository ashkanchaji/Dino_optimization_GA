import random
from .selection import TournamentSelection, RouletteWheelSelection
from .crossover import SinglePointCrossover, UniformCrossover
from .mutation import RandomMutation
from dino.agent import ScriptedDinoAgent


class GeneticAlgorithm:
    """Genetic Algorithm for evolving dino agents."""
    
    def __init__(
        self,
        population_size,
        genome_length,
        min_gene_value,
        max_gene_value,
        elitism,
        selection_method,
        crossover_method,
        mutation_rate,
        prob_swap,
        tournament_size,
        game_class,
        seed_genome=None
    ):
        """
        Initialize the genetic algorithm.
        
        Args:
            population_size: Number of individuals in population
            genome_length: Length of each genome (number of obstacles)
            min_gene_value: Minimum value for genes
            max_gene_value: Maximum value for genes
            elitism: Number of best individuals to keep unchanged
            selection_method: "tournament" or "roulette"
            crossover_method: "single-point" or "uniform"
            mutation_rate: Probability of mutation per gene
            prob_swap: Probability for uniform crossover
            tournament_size: Size of tournament for tournament selection
            game_class: DinoGame class reference
            seed_genome: Optional genome to seed the initial population
        """
        self.population_size = population_size
        self.genome_length = genome_length
        self.min_gene_value = min_gene_value
        self.max_gene_value = max_gene_value
        self.elitism = elitism
        self.game_class = game_class
        
        # Initialize operators
        if selection_method == "tournament":
            self.selection = TournamentSelection(tournament_size)
        elif selection_method == "roulette":
            self.selection = RouletteWheelSelection()
        else:
            raise ValueError(f"Unknown selection method: {selection_method}")
        
        if crossover_method == "single-point":
            self.crossover = SinglePointCrossover()
        elif crossover_method == "uniform":
            self.crossover = UniformCrossover(prob_swap)
        else:
            raise ValueError(f"Unknown crossover method: {crossover_method}")
        
        self.mutation = RandomMutation(mutation_rate, min_gene_value, max_gene_value, step=10)
        
        # Initialize population
        self.population = self._create_initial_population(seed_genome)
    
    def _create_initial_population(self, seed_genome=None):
        """
        Create initial random population.
        If seed_genome is provided, seed the population with it and variations.
        """
        population = []
        
        if seed_genome is not None:
            # Add the seed genome as-is
            population.append(seed_genome[:])
            
            # Create variations of the seed genome (small mutations)
            num_variants = min(self.population_size // 2, 20)
            light_mutation = RandomMutation(0.15, self.min_gene_value, self.max_gene_value, step=5)
            for _ in range(num_variants - 1):
                variant = light_mutation.mutate(seed_genome[:])
                population.append(variant)
        
        # Fill remaining population with random genomes
        while len(population) < self.population_size:
            genome = [random.randint(self.min_gene_value, self.max_gene_value) 
                     for _ in range(self.genome_length)]
            population.append(genome)
        
        return population
    
    def evaluate_fitness(self, population):
        """
        Evaluate fitness for all individuals in population.
        
        Args:
            population: List of genomes
        
        Returns:
            List of fitness values
        """
        fitnesses = []
        
        for genome in population:
            # Create agent with this genome
            agent = ScriptedDinoAgent(genome, max_obstacles=self.genome_length)
            
            # Create game instance
            game = self.game_class(obstacles_file="obstacles.json")
            
            # Simulate episode and get fitness
            fitness = game.simulate_episode(agent)
            fitnesses.append(fitness)
        
        return fitnesses
    
    def run_generation(self, population):
        """
        Run one generation of the genetic algorithm.
        
        Args:
            population: Current population
        
        Returns:
            Tuple of (new_population, best_genome, best_fitness)
        """
        # Evaluate fitness
        fitnesses = self.evaluate_fitness(population)
        
        # Find best individual
        best_idx = fitnesses.index(max(fitnesses))
        best_genome = population[best_idx][:]
        best_fitness = fitnesses[best_idx]
        
        # Sort population by fitness for elitism
        sorted_indices = sorted(range(len(fitnesses)), key=lambda i: fitnesses[i], reverse=True)
        elite_individuals = [population[i][:] for i in sorted_indices[:self.elitism]]
        
        # Selection
        selected = self.selection.select(population, fitnesses)
        
        # TODO: Create new population using crossover and mutation
        new_population = []
        
        # Add elite individuals first (already implemented)
        new_population.extend(elite_individuals)
        
        # TODO: Generate remaining individuals to fill the population
        # Steps:
        # 1. While new_population size < population_size:
        #    a. Randomly select two parents from 'selected' list
        #    b. Apply crossover to create two children
        #    c. Apply mutation to both children
        #    d. Add children to new_population (be careful not to exceed population_size)
        # 
        # Hint: Use random.choice() to select parents
        # Hint: Use self.crossover.crossover() for crossover
        # Hint: Use self.mutation.mutate() for mutation
        
        while len(new_population) < self.population_size:
             # TODO: Select two parents
            parent1 = random.choice(selected)
            parent2 = random.choice(selected)
            
            # TODO: Apply crossover to get two children
            child1, child2 = self.crossover.crossover(parent1, parent2)
            
            # TODO: Apply mutation to both children
            child1 = self.mutation.mutate(child1)
            child2 = self.mutation.mutate(child2)
            
            # Add children to new population
            if child1 is not None:
                new_population.append(child1)
            if len(new_population) < self.population_size and child2 is not None:
                new_population.append(child2)
        
        return new_population[:self.population_size], best_genome, best_fitness
    
    def run(self, num_generations, log=True):
        """
        Run the genetic algorithm for specified number of generations.
        
        Args:
            num_generations: Number of generations to run
            log: Whether to print progress
        
        Returns:
            Tuple of (best_genome, best_fitness_history)
        """
        best_fitness_history = []
        overall_best_genome = None
        overall_best_fitness = float('-inf')
        
        for gen in range(num_generations):
            self.population, best_genome, best_fitness = self.run_generation(self.population)
            
            best_fitness_history.append(best_fitness)
            
            if best_fitness > overall_best_fitness:
                overall_best_fitness = best_fitness
                overall_best_genome = best_genome[:]
            
            if log:
                print(f"Generation {gen + 1}/{num_generations}: Best Fitness = {best_fitness:.2f}")
        
        return overall_best_genome, best_fitness_history
