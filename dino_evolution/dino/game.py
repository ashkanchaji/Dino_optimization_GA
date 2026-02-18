import json
import os


class DinoGame:
    """
    A simple 2D side-scrolling dino game.
    The dino is fixed at x=100, and obstacles move left.
    """
    
    def __init__(self, obstacles_file="obstacles.json", game_speed=5):
        self.dino_x = 100
        self.dino_y = 0
        self.dino_width = 40
        self.dino_height = 40
        self.velocity_y = 0
        self.gravity = 1.0
        self.jump_velocity = 18
        self.ground_level = 0
        self.game_speed = game_speed
        
        # Load obstacles from JSON file
        if os.path.exists(obstacles_file):
            with open(obstacles_file, 'r') as f:
                self.obstacle_templates = json.load(f)
        else:
            raise FileNotFoundError(f"Obstacles file '{obstacles_file}' not found.")
        
        # Initialize game state
        self.obstacles = []
        self.time_alive = 0
        self.obstacles_passed = 0
        self.num_jumps = 0
        self.is_on_ground = True
    
    def reset(self):
        """Reset the game to initial state."""
        self.dino_y = self.ground_level
        self.velocity_y = 0
        self.is_on_ground = True
        
        # Create a fresh copy of obstacles from templates
        self.obstacles = [obs.copy() for obs in self.obstacle_templates]
        
        self.time_alive = 0
        self.obstacles_passed = 0
        self.num_jumps = 0
        
        return self._get_state()
    
    def step(self, action):
        """
        Execute one step of the game.
        action: 0 = NO_OP, 1 = JUMP
        Returns: (state, reward, done, info)
        """
        # Handle jump action
        if action == 1 and self.is_on_ground:
            self.velocity_y = self.jump_velocity
            self.is_on_ground = False
            self.num_jumps += 1
        
        # Apply gravity (pulls down, decreases velocity)
        self.velocity_y -= self.gravity
        self.dino_y += self.velocity_y
        
        # Ground collision
        if self.dino_y <= self.ground_level:
            self.dino_y = self.ground_level
            self.velocity_y = 0
            self.is_on_ground = True
        
        # Move obstacles left
        for obs in self.obstacles:
            obs['x'] -= self.game_speed
        
        # Check collision with obstacles
        done = False
        dino_rect = {
            'x': self.dino_x,
            'y': self.dino_y,
            'width': self.dino_width,
            'height': self.dino_height
        }
        
        for i, obs in enumerate(self.obstacles):
            if i < self.obstacles_passed:
                continue
            
            # Check if obstacle passed
            if obs['x'] + obs['width'] < self.dino_x:
                self.obstacles_passed += 1
                continue
            
            # Check collision (only with upcoming obstacles)
            if self._check_collision(dino_rect, obs):
                done = True
                break
        
        # Check if all obstacles have been passed (success!)
        if self.obstacles_passed >= len(self.obstacles):
            done = True
        
        # Increment time
        self.time_alive += 1
        
        # Simple reward: 1 per time step
        reward = 1
        
        # Get current state
        state = self._get_state()
        
        # Build info dict
        info = {
            'time_alive': self.time_alive,
            'obstacles_passed': self.obstacles_passed,
            'num_jumps': self.num_jumps
        }
        
        return state, reward, done, info
    
    def _get_state(self):
        """Get current state representation."""
        # Find next obstacle that hasn't been passed
        distance_to_next = 1000  # Large default value
        obstacle_index = len(self.obstacles)
        
        for i in range(self.obstacles_passed, len(self.obstacles)):
            obs = self.obstacles[i]
            if obs['x'] >= self.dino_x:
                distance_to_next = obs['x'] - self.dino_x
                obstacle_index = i
                break
        
        return {
            'distance_to_next_obstacle': distance_to_next,
            'obstacle_index': obstacle_index,
            'is_on_ground': self.is_on_ground
        }
    
    def _check_collision(self, rect1, rect2):
        """Check if two rectangles collide."""
        # rect format: {'x': x, 'y': y, 'width': w, 'height': h}
        # Note: y=0 is ground, obstacles have y=0
        rect1_bottom = rect1['y'] + rect1['height']
        rect2_bottom = rect2.get('y', 0) + rect2['height']
        
        # Check overlap
        x_overlap = (rect1['x'] < rect2['x'] + rect2['width'] and
                     rect1['x'] + rect1['width'] > rect2['x'])
        y_overlap = (rect1['y'] < rect2_bottom and
                     rect1_bottom > rect2.get('y', 0))
        
        return x_overlap and y_overlap
    
    def simulate_episode(self, agent, max_steps=10000):
        """
        Simulate a full episode with the given agent.
        Returns the fitness value.
        """
        state = self.reset()
        agent.reset_episode()
        
        for _ in range(max_steps):
            action = agent.act(state)
            state, reward, done, info = self.step(action)
            
            if done:
                break
        
        return self.compute_fitness(info)
    
    def compute_fitness(self, info):
        """
        Compute fitness based on game performance.
        Higher is better.
        
        TODO: Implement the fitness function.
        Available info fields:
        - info['obstacles_passed']: Number of obstacles successfully passed (int)
        - info['time_alive']: Number of time steps the agent survived (int)
        - info['num_jumps']: Number of jumps the agent performed (int)
        
        Hints:
        - Passing obstacles should be heavily rewarded
        - Staying alive longer is good
        - Too many jumps might indicate inefficiency (optional penalty)
        - Return a single float value (higher = better performance)
        """
        # TODO: Replace this placeholder with your fitness calculation

        obstacles_score = 100 * info.get('obstacles_passed', 0)
        survival_score = info.get('time_alive', 0)
        jump_penalty = 0.5 * info.get('num_jumps', 0)
        fitness = float(obstacles_score + survival_score - jump_penalty)
        return fitness
