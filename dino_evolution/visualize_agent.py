import json
from dino import DinoGame, ScriptedDinoAgent, run_visualization


def main():
    print("=" * 60)
    print("DINO EVOLUTION - Agent Visualizer")
    print("=" * 60)
    
    # Load obstacles to determine genome length
    with open('obstacles.json', 'r') as f:
        obstacles = json.load(f)
    genome_length = len(obstacles)
    
    # Load best genome
    try:
        with open('agent_best.txt', 'r') as f:
            genome_str = f.read().strip()
            genome = list(map(int, genome_str.split(',')))
    except FileNotFoundError:
        print("Error: agent_best.txt not found!")
        print("Please run 'python run_evolution.py' first to create a trained agent.")
        return
    except Exception as e:
        print(f"Error loading genome: {e}")
        return
    
    if len(genome) != genome_length:
        print(f"Warning: Genome length mismatch. Expected {genome_length}, got {len(genome)}")
    
    print(f"Loaded genome with {len(genome)} genes")
    print()
    
    # Create agent
    agent = ScriptedDinoAgent(genome, max_obstacles=genome_length)
    
    # Test agent without visualization first
    game = DinoGame(obstacles_file='obstacles.json')
    fitness = game.simulate_episode(agent)
    
    print(f"Agent fitness: {fitness:.2f}")
    print()
    print("Starting visualization...")
    print("Close the window to exit.")
    print("=" * 60)
    
    # Run visualization
    run_visualization(agent, game_speed_multiplier=1.0)


if __name__ == '__main__':
    main()
