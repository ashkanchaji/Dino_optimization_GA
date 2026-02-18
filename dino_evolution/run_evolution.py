import argparse
import json
from algorithm import GeneticAlgorithm
from dino import DinoGame, ScriptedDinoAgent, run_visualization


def main():
    parser = argparse.ArgumentParser(description="Run genetic algorithm for Dino Evolution")
    parser.add_argument('--generations', type=int, default=100, help='Number of generations')
    parser.add_argument('--population', type=int, default=100, help='Population size')
    parser.add_argument('--elitism', type=int, default=2, help='Number of elite individuals')
    parser.add_argument('--mutation-rate', type=float, default=0.05, help='Mutation rate')
    parser.add_argument('--selection', type=str, default='tournament', 
                        choices=['tournament', 'roulette'], help='Selection method')
    parser.add_argument('--tournament-size', type=int, default=3, help='Tournament size')
    parser.add_argument('--crossover', type=str, default='single-point',
                        choices=['single-point', 'uniform'], help='Crossover method')
    parser.add_argument('--prob-swap', type=float, default=0.5, help='Probability for uniform crossover')
    parser.add_argument('--visualize', action='store_true', help='Visualize best agent after evolution')
    parser.add_argument('--output', type=str, default='agent_best.txt', help='Output file for best genome')
    parser.add_argument('--plot', action='store_true', help='Plot fitness over generations')
    
    args = parser.parse_args()
    
    # Load obstacles to determine genome length
    with open('obstacles.json', 'r') as f:
        obstacles = json.load(f)
    genome_length = len(obstacles)
    
    # Try to load existing best agent
    seed_genome = None
    try:
        with open(args.output, 'r') as f:
            genome_str = f.read().strip()
            seed_genome = list(map(int, genome_str.split(',')))
            if len(seed_genome) == genome_length:
                # Evaluate the loaded genome
                agent = ScriptedDinoAgent(seed_genome, genome_length)
                game = DinoGame(obstacles_file='obstacles.json')
                seed_fitness = game.simulate_episode(agent)
                print("=" * 60)
                print(f"Loaded previous best agent from {args.output}")
                print(f"Previous best fitness: {seed_fitness:.2f}")
                print("Population will be seeded with this agent")
                print("=" * 60)
            else:
                print(f"Warning: Genome length mismatch in {args.output}, starting fresh")
                seed_genome = None
    except FileNotFoundError:
        print(f"No previous agent found at {args.output}, starting fresh")
    except Exception as e:
        print(f"Could not load previous agent: {e}, starting fresh")
        seed_genome = None
    
    print("=" * 60)
    print("DINO EVOLUTION - Genetic Algorithm")
    print("=" * 60)
    print(f"Genome length: {genome_length} (number of obstacles)")
    print(f"Population size: {args.population}")
    print(f"Generations: {args.generations}")
    print(f"Selection: {args.selection}")
    print(f"Crossover: {args.crossover}")
    print(f"Mutation rate: {args.mutation_rate}")
    print(f"Elitism: {args.elitism}")
    print("=" * 60)
    print()
    
    # Gene value range (jump distances in pixels)
    min_gene_value = 10
    max_gene_value = 300
    
    # Create genetic algorithm
    ga = GeneticAlgorithm(
        population_size=args.population,
        genome_length=genome_length,
        min_gene_value=min_gene_value,
        max_gene_value=max_gene_value,
        elitism=args.elitism,
        selection_method=args.selection,
        crossover_method=args.crossover,
        mutation_rate=args.mutation_rate,
        prob_swap=args.prob_swap,
        tournament_size=args.tournament_size,
        game_class=DinoGame,
        seed_genome=seed_genome
    )
    
    # Run evolution
    print("Starting evolution...")
    best_genome, fitness_history = ga.run(args.generations, log=True)
    
    print()
    print("=" * 60)
    print(f"Evolution complete!")
    print(f"Best fitness: {max(fitness_history):.2f}")
    print("=" * 60)
    
    # Save best genome
    with open(args.output, 'w') as f:
        genome_str = ','.join(map(str, best_genome))
        f.write(genome_str)
    print(f"Best genome saved to {args.output}")
    
    # Plot fitness if requested
    if args.plot:
        try:
            import matplotlib.pyplot as plt
            plt.figure(figsize=(10, 6))
            plt.plot(fitness_history, linewidth=2)
            plt.xlabel('Generation')
            plt.ylabel('Best Fitness')
            plt.title('Fitness Evolution Over Generations')
            plt.grid(True, alpha=0.3)
            plt.tight_layout()
            plt.savefig('fitness_plot.png', dpi=150)
            print("Fitness plot saved to fitness_plot.png")
            plt.show()
        except Exception as e:
            print(f"Could not create plot: {e}")
    
    # Visualize best agent if requested
    if args.visualize:
        print("\nStarting visualization of best agent...")
        best_agent = ScriptedDinoAgent(best_genome, max_obstacles=genome_length)
        run_visualization(best_agent, game_speed_multiplier=1.0)


if __name__ == '__main__':
    main()
