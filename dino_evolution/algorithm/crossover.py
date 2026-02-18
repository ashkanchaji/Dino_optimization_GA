import random


class SinglePointCrossover:
    """Single-point crossover operator."""
    
    def crossover(self, parent1_genome, parent2_genome):
        """
        Perform single-point crossover.
        
        Args:
            parent1_genome: First parent genome (list of ints)
            parent2_genome: Second parent genome (list of ints)
        
        Returns:
            Tuple of (child1_genome, child2_genome)
        
        TODO: Implement single-point crossover.
        Steps:
        1. Choose a random crossover point in the genome (between 1 and length-1)
        2. Create child1 by taking genes from parent1 up to the point,
           then genes from parent2 from the point onward
        3. Create child2 by doing the opposite (parent2 then parent1)
        4. Return both children as a tuple
        
        Example:
        parent1 = [1, 2, 3, 4, 5]
        parent2 = [6, 7, 8, 9, 10]
        point = 2
        child1 = [1, 2, 8, 9, 10]
        child2 = [6, 7, 3, 4, 5]
        """
        length = len(parent1_genome)
        
        # Handle edge case
        if length <= 1:
            return parent1_genome[:], parent2_genome[:]
        
        # TODO: Choose a random crossover point (use random.randint)
        point = random.randint(1, length - 1)
        
        # TODO: Create child1 and child2 by combining parts of parents
        child1 = parent1_genome[:point] + parent2_genome[point:]
        child2 = parent2_genome[:point] + parent1_genome[point:]
        
        return child1, child2


class UniformCrossover:
    """Uniform crossover operator."""
    
    def __init__(self, prob_swap=0.5):
        """
        Args:
            prob_swap: Probability of swapping genes between parents
        """
        self.prob_swap = prob_swap
    
    def crossover(self, parent1_genome, parent2_genome):
        """
        Perform uniform crossover.
        
        Args:
            parent1_genome: First parent genome (list of ints)
            parent2_genome: Second parent genome (list of ints)
        
        Returns:
            Tuple of (child1_genome, child2_genome)
        """
        length = len(parent1_genome)
        
        child1 = []
        child2 = []
        
        for i in range(length):
            if random.random() < self.prob_swap:
                # Swap genes
                child1.append(parent2_genome[i])
                child2.append(parent1_genome[i])
            else:
                # Keep genes
                child1.append(parent1_genome[i])
                child2.append(parent2_genome[i])
        
        return child1, child2
