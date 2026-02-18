import pygame
import sys
from .game import DinoGame


def run_visualization(agent, game_speed_multiplier=1.0, window_width=800, window_height=300):
    """
    Visualize the dino game with pygame.
    
    Args:
        agent: Agent to control the dino
        game_speed_multiplier: Speed multiplier for visualization
        window_width: Window width in pixels
        window_height: Window height in pixels
    """
    pygame.init()
    
    # Create window
    screen = pygame.display.set_mode((window_width, window_height))
    pygame.display.set_caption("Dino Evolution Visualizer")
    clock = pygame.time.Clock()
    
    # Create game instance
    game = DinoGame(obstacles_file="obstacles.json", game_speed=5 * game_speed_multiplier)
    
    # Colors
    BLACK = (0, 0, 0)
    WHITE = (255, 255, 255)
    GREEN = (0, 200, 0)
    RED = (200, 0, 0)
    
    # Ground level in screen coordinates
    ground_y = window_height - 80
    
    # Reset game
    state = game.reset()
    agent.reset_episode()
    
    # Font for displaying info
    font = pygame.font.Font(None, 24)
    
    running = True
    done = False
    
    while running and not done:
        # Handle events
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
        
        # Get action from agent
        action = agent.act(state)
        
        # Step game
        state, reward, done, info = game.step(action)
        
        # Clear screen
        screen.fill(WHITE)
        
        # Draw ground line
        pygame.draw.line(screen, BLACK, (0, ground_y), (window_width, ground_y), 2)
        
        # Draw dino
        dino_screen_x = game.dino_x
        dino_screen_y = ground_y - game.dino_y - game.dino_height
        dino_rect = pygame.Rect(dino_screen_x, dino_screen_y, game.dino_width, game.dino_height)
        pygame.draw.rect(screen, GREEN, dino_rect)
        
        # Draw obstacles
        for obs in game.obstacles:
            obs_screen_x = obs['x']
            obs_screen_y = ground_y - obs['height']
            
            # Only draw if on screen
            if obs_screen_x + obs['width'] > 0 and obs_screen_x < window_width:
                obs_rect = pygame.Rect(obs_screen_x, obs_screen_y, obs['width'], obs['height'])
                pygame.draw.rect(screen, RED, obs_rect)
        
        # Display info
        info_text = [
            f"Time: {info['time_alive']}",
            f"Obstacles: {info['obstacles_passed']}",
            f"Jumps: {info['num_jumps']}",
            f"Fitness: {game.compute_fitness(info):.1f}"
        ]
        
        y_offset = 10
        for text in info_text:
            text_surface = font.render(text, True, BLACK)
            screen.blit(text_surface, (10, y_offset))
            y_offset += 25
        
        # Update display
        pygame.display.flip()
        
        # Control frame rate
        clock.tick(60)
    
    # Show final screen for a moment if done
    if done:
        final_text = font.render("GAME OVER - Press any key", True, RED)
        text_rect = final_text.get_rect(center=(window_width // 2, window_height // 2))
        screen.blit(final_text, text_rect)
        pygame.display.flip()
        
        waiting = True
        while waiting:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    waiting = False
                if event.type == pygame.KEYDOWN:
                    waiting = False
            clock.tick(10)
    
    pygame.quit()
