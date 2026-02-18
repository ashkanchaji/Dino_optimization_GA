class ScriptedDinoAgent:
    """
    Agent that uses a scripted genome to decide when to jump.
    Each gene in the genome represents the planned jump distance for a specific obstacle.
    """
    
    def __init__(self, genome, max_obstacles):
        """
        Args:
            genome: List of integers, one per obstacle. Each gene is the distance
                    at which to jump for that obstacle.
            max_obstacles: Total number of obstacles in the game.
        """
        self.genome = genome
        self.max_obstacles = max_obstacles
        self.current_obstacle_index = 0
        self.used_for_current_obstacle = False
    
    def reset_episode(self):
        """Reset internal state for a new episode."""
        self.current_obstacle_index = 0
        self.used_for_current_obstacle = False
    
    def act(self, state):
        """
        Decide action based on current state and genome.
        
        Args:
            state: Dict with keys:
                - 'distance_to_next_obstacle': float
                - 'obstacle_index': int
                - 'is_on_ground': bool
        
        Returns:
            action: 0 (NO_OP) or 1 (JUMP)
        """
        obstacle_index = state['obstacle_index']
        distance_to_next = state['distance_to_next_obstacle']
        is_on_ground = state['is_on_ground']
        
        # If we've gone past all obstacles, do nothing
        if obstacle_index >= self.max_obstacles:
            return 0
        
        # If we've moved to a new obstacle, reset the flag
        if obstacle_index != self.current_obstacle_index:
            self.current_obstacle_index = obstacle_index
            self.used_for_current_obstacle = False
        
        # Get the jump distance for this obstacle from genome
        gene_distance = self.genome[self.current_obstacle_index]
        
        # Jump if we're close enough, on the ground, and haven't jumped for this obstacle yet
        if (not self.used_for_current_obstacle and 
            is_on_ground and 
            distance_to_next <= gene_distance):
            self.used_for_current_obstacle = True
            return 1  # JUMP
        
        return 0  # NO_OP
