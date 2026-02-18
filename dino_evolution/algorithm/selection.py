import random
import numpy as np


class TournamentSelection:
    """Tournament selection operator."""
    
    def __init__(self, tournament_size):
        self.tournament_size = tournament_size
    
    def select(self, population, fitnesses):
        """
        Select individuals using tournament selection.
        
        Args:
            population: List of genomes
            fitnesses: List of fitness values
        
        Returns:
            List of selected individuals (same size as population)
        """
        selected = []
        pop_size = len(population)
        
        # TODO: Implement tournament selection
        # For each position in the new population:
        #   1. Randomly select tournament_size individuals from the population
        #   2. Compare their fitness values
        #   3. Select the individual with the highest fitness
        #   4. Add a COPY of that individual's genome to selected
        # Repeat pop_size times to fill the selected list
        
        # Hint: Use random.sample() to pick random indices
        # Hint: Use np.argmax() to find the index of maximum fitness
        # Hint: Make sure to copy genomes (use [:] or .copy())
        
        for _ in range(pop_size):
            indices = random.sample(range(pop_size), k=self.tournament_size)
            tournament_fitnesses = [fitnesses[i] for i in indices]
            winner_local_idx = int(np.argmax(tournament_fitnesses))
            winner_idx = indices[winner_local_idx]
            selected.append(population[winner_idx][:])
        
        return selected


class RouletteWheelSelection:
    """Fitness-proportionate (roulette wheel) selection operator."""
    
    def select(self, population, fitnesses):
        """
        Select individuals using roulette wheel selection.
        
        Args:
            population: List of genomes
            fitnesses: List of fitness values
        
        Returns:
            List of selected individuals (same size as population)
        """
        selected = []
        pop_size = len(population)
        
        # Handle negative or zero fitnesses by shifting
        min_fitness = min(fitnesses)
        if min_fitness <= 0:
            shifted_fitnesses = [f - min_fitness + 1 for f in fitnesses]
        else:
            shifted_fitnesses = fitnesses
        
        total_fitness = sum(shifted_fitnesses)
        
        # Avoid division by zero
        if total_fitness == 0:
            # If all fitnesses are equal, select randomly
            for _ in range(pop_size):
                selected.append(random.choice(population)[:])
            return selected
        
        # Calculate selection probabilities
        probabilities = [f / total_fitness for f in shifted_fitnesses]
        
        # Select individuals
        for _ in range(pop_size):
            selected_idx = np.random.choice(len(population), p=probabilities)
            selected.append(population[selected_idx][:])  # Copy genome
        
        return selected
