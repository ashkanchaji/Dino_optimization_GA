import random


class RandomMutation:
    """Random mutation operator."""
    
    def __init__(self, mutation_rate, min_value, max_value, step=1):
        """
        Args:
            mutation_rate: Probability of mutating each gene
            min_value: Minimum gene value
            max_value: Maximum gene value
            step: Step size for perturbation
        """
        self.mutation_rate = mutation_rate
        self.min_value = min_value
        self.max_value = max_value
        self.step = step
    
    def mutate(self, genome):
        """
        Mutate a genome.
        
        Args:
            genome: List of integers
        
        Returns:
            Mutated genome (new list)
        
        TODO: Implement mutation.
        For each gene in the genome:
        1. With probability mutation_rate, mutate the gene:
           - Either perturb it by adding/subtracting self.step
           - Or randomize it completely within [min_value, max_value]
        2. Make sure the mutated value stays within [min_value, max_value]
        3. If not mutating, keep the original gene value
        
        Hint: Use random.random() to generate probability
        Hint: Use random.choice([-self.step, self.step]) for perturbation
        Hint: Use random.randint(min_value, max_value) for randomization
        Hint: Use max(min_value, min(max_value, value)) to clamp values
        """
        mutated = []
        
        for gene in genome:
            # TODO: Check if this gene should mutate (compare random.random() with mutation_rate)
            if random.random() < self.mutation_rate:
                # TODO: Decide whether to perturb (70% chance) or randomize (30% chance)
                if random.random() < 0.7:
                    new_gene = gene + random.choice([-self.step, self.step])
                else:
                    new_gene = random.randint(self.min_value, self.max_value)
                
                # TODO: Clamp new_gene to be within [min_value, max_value]
                new_gene = max(self.min_value, min(self.max_value, new_gene))
                
                mutated.append(new_gene)
            else:
                # No mutation, keep original gene
                mutated.append(gene)
        
        return mutated
