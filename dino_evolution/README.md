# Dino Evolution

A simple evolutionary Dino Chrome-style game where a Genetic Algorithm (GA) evolves scripted action plans to control a dinosaur character avoiding obstacles.

## Overview

This project implements a 2D side-scrolling game similar to Chrome's Dino game, but with an evolutionary twist. Instead of using neural networks, the agent uses a **scripted genome**: each gene controls when to jump for a specific obstacle.

### Key Features

- **Fixed, Deterministic Obstacles**: All obstacles are loaded from `obstacles.json` and remain constant across all runs, generations, and individuals.
- **Genome Representation**: Each genome is a list of integers where gene `i` represents the planned jump distance (in pixels) for obstacle `i`.
- **Simple Action Space**: The agent can perform two actions: NO_OP (0) and JUMP (1).
- **Genetic Algorithm**: Uses selection, crossover, and mutation to evolve optimal jump distances for each obstacle.

## How It Works

The agent decides to jump based on its genome:

- When the i-th obstacle is the next upcoming obstacle
- If the distance to that obstacle is ≤ gene[i]
- If the dino is on the ground
- If the agent hasn't already jumped for that obstacle
- Then: JUMP once

The GA evolves these per-obstacle jump distances to maximize performance (obstacles passed + time alive - jump penalty).

## Installation

1. Clone or download this repository
2. Install dependencies:

```bash
pip install -r requirements.txt
```

Requirements:

- Python 3.10+
- pygame
- numpy
- matplotlib

## Usage

### Run Evolution

Train an agent using the genetic algorithm:

```bash
python run_evolution.py
```

**Resume Training**: If you run evolution multiple times with the same `--output` file, the algorithm will automatically load the previous best agent and seed the new population with it. This allows you to continue improving your agent across multiple runs!

Available options:

- `--generations N`: Number of generations to run (default: 100)
- `--population N`: Population size (default: 100)
- `--elitism N`: Number of elite individuals to preserve (default: 2)
- `--mutation-rate F`: Mutation probability per gene (default: 0.05)
- `--selection METHOD`: Selection method: "tournament" or "roulette" (default: "tournament")
- `--tournament-size N`: Tournament size for tournament selection (default: 3)
- `--crossover METHOD`: Crossover method: "single-point" or "uniform" (default: "single-point")
- `--prob-swap F`: Swap probability for uniform crossover (default: 0.5)
- `--visualize`: Visualize the best agent after evolution
- `--plot`: Plot fitness over generations
- `--output FILE`: Output file for best genome (default: "agent_best.txt")

Example with custom parameters:

```bash
python run_evolution.py --generations 50 --population 50 --mutation-rate 0.1 --visualize --plot
```

Example of resuming training:

```bash
# First run - trains from scratch
python run_evolution.py --generations 50 --population 100

# Second run - automatically loads and improves the previous best agent
python run_evolution.py --generations 50 --population 100

# Third run - continues from the best of the previous runs
python run_evolution.py --generations 50 --population 100
```

### Visualize Trained Agent

After running evolution, visualize the best agent:

```bash
python visualize_agent.py
```

This will:

1. Load the best genome from `agent_best.txt`
2. Calculate and display its fitness
3. Show a pygame visualization of the agent playing the game

Close the visualization window to exit.

## Project Structure

```
dino_evolution/
├── requirements.txt          # Python dependencies
├── obstacles.json           # Fixed obstacle configuration (READ-ONLY)
├── agent_best.txt          # Best genome (created after training)
├── README.md               # This file
├── run_evolution.py        # Main script to run evolution
├── visualize_agent.py      # Script to visualize trained agent
├── dino/                   # Game logic package
│   ├── __init__.py
│   ├── game.py            # DinoGame class
│   ├── agent.py           # ScriptedDinoAgent class
│   └── visualizer.py      # Pygame visualization
└── algorithm/              # Genetic algorithm package
    ├── __init__.py
    ├── evolution.py       # Main GA implementation
    ├── selection.py       # Selection operators
    ├── crossover.py       # Crossover operators
    └── mutation.py        # Mutation operators
```

## Obstacles Configuration

The `obstacles.json` file contains a fixed list of obstacles. Each obstacle is defined by:

- `x`: Horizontal position in pixels
- `width`: Obstacle width in pixels
- `height`: Obstacle height in pixels

**Important**: This file is read-only and must never be modified during runtime. All agents, generations, and runs use the exact same obstacle configuration.

## Fitness Function

Fitness is calculated as:

```
fitness = 100 × obstacles_passed + time_alive - 0.5 × num_jumps
```

This rewards:

- Passing obstacles (primary goal)
- Staying alive longer
- Minimizing unnecessary jumps (efficiency)

## Example Run

```bash
# Train for 100 generations with visualization and plotting
python run_evolution.py --generations 100 --population 100 --plot --visualize

# Later, visualize the trained agent again
python visualize_agent.py
```

## Algorithm Details

### Selection Methods

- **Tournament Selection**: Randomly picks k individuals and selects the best
- **Roulette Wheel Selection**: Fitness-proportionate selection

### Crossover Methods

- **Single-Point Crossover**: Swaps genome segments at a random point
- **Uniform Crossover**: Each gene has a probability of being swapped

### Mutation

- With probability `mutation_rate`, each gene is either:
  - Perturbed by a small step (±10 pixels), or
  - Randomly reassigned within the valid range [10, 300]

### Elitism

The top N individuals are preserved unchanged into the next generation.

## Notes

- The game runs at 60 FPS during visualization
- Game speed can be adjusted in the visualizer
- All randomness is handled by Python's `random` module
- No external web access is required
- The game automatically terminates when the agent successfully passes all obstacles
- Previous best agents are automatically loaded and used to seed new populations when resuming training

## License

This is a demonstration project for educational purposes.
