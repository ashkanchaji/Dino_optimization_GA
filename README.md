# Dino Optimization using Genetic Algorithm

A genetic algorithm implementation for optimizing agent behavior in a Chrome Dino-style game. This project uses evolutionary computation techniques to evolve scripted agents that can navigate through a fixed obstacle course.

## Overview

This project demonstrates the application of Genetic Algorithms (GA) to optimize agent behavior in a 2D side-scrolling game similar to Chrome's offline Dino game. Unlike neural network approaches, this implementation uses a **scripted genome representation** where each gene directly controls the jumping decision for a specific obstacle.

### Key Features

- **Fixed, Deterministic Environment**: All 45 obstacles are loaded from `obstacles.json` and remain constant across all runs
- **Direct Genome Encoding**: Each genome is a list of 45 integers representing optimal jump distances for each obstacle
- **Evolutionary Operators**: Tournament/Roulette selection, Single-point/Uniform crossover, and adaptive mutation
- **Incremental Training**: Resume training from previous best agents across multiple sessions
- **Visual Feedback**: Real-time visualization of agent performance and fitness progression plots

## Genetic Algorithm Approach

### Genome Representation

Each individual in the population is represented by a genome of 45 integer values:

```
Genome = [g₀, g₁, g₂, ..., g₄₄]
```

Where `gᵢ` represents the distance (in pixels) at which the agent should jump for obstacle `i`. Gene values range from 10 to 300 pixels.

### Fitness Function

The fitness function balances three objectives:

```
Fitness = (100 × obstacles_passed) + time_alive - (0.5 × num_jumps)
```

Components:
- **obstacles_passed**: Number of obstacles successfully cleared (primary objective, ×100 weight)
- **time_alive**: Survival time in frames (secondary objective)
- **num_jumps**: Total jumps executed (efficiency penalty, ×0.5)

### Evolutionary Operators

**Selection Methods:**
- Tournament Selection: Randomly samples k individuals and selects the fittest
- Roulette Wheel Selection: Fitness-proportionate probabilistic selection

**Crossover Methods:**
- Single-Point Crossover: Splits genomes at random point and exchanges segments
- Uniform Crossover: Each gene has independent probability of being swapped

**Mutation:**
- Random Mutation: Each gene has probability of being modified
  - 70% chance: Perturbation (±10 pixels)
  - 30% chance: Complete randomization within valid range

**Elitism:**
- Top N individuals are preserved unchanged to ensure monotonic improvement

## Installation

### Requirements

- Python 3.10+
- pygame
- numpy
- matplotlib

### Setup

1. Clone the repository:
```bash
git clone https://github.com/yourusername/Dino_optimization_GA.git
cd Dino_optimization_GA
```

2. Install dependencies:
```bash
pip install -r dino_evolution/requirements.txt
```

## Usage

### Training the Agent

Run the genetic algorithm to evolve an optimal agent:

```bash
python dino_evolution/run_evolution.py [options]
```

**Quick start:**
```bash
python dino_evolution/run_evolution.py --generations 100 --population 100 --plot
```

**Advanced configuration:**
```bash
python dino_evolution/run_evolution.py \
    --generations 150 \
    --population 200 \
    --elitism 5 \
    --mutation-rate 0.08 \
    --selection tournament \
    --tournament-size 5 \
    --crossover single-point \
    --visualize \
    --plot
```

### Command-Line Options

| Option | Type | Default | Description |
|--------|------|---------|-------------|
| `--generations` | int | 100 | Number of generations to evolve |
| `--population` | int | 100 | Population size per generation |
| `--elitism` | int | 2 | Number of elite individuals preserved |
| `--mutation-rate` | float | 0.05 | Per-gene mutation probability |
| `--selection` | string | tournament | Selection method (tournament/roulette) |
| `--tournament-size` | int | 3 | Tournament size for tournament selection |
| `--crossover` | string | single-point | Crossover method (single-point/uniform) |
| `--swap-prob` | float | 0.5 | Swap probability for uniform crossover |
| `--visualize` | flag | - | Show agent visualization after training |
| `--plot` | flag | - | Generate fitness progression plot |
| `--output` | string | agent_best.txt | Output file for best genome |

### Visualizing the Agent

After training, visualize the best agent's performance:

```bash
python dino_evolution/visualize_agent.py
```

This displays:
1. Best genome fitness score
2. Real-time graphical visualization of the agent navigating obstacles

### Resume Training

The system automatically saves and loads the best agent:

```bash
# Initial training
python dino_evolution/run_evolution.py --generations 50 --population 100

# Continue training from best agent
python dino_evolution/run_evolution.py --generations 50 --population 100
```

The algorithm automatically:
- Loads previous best agent from `agent_best.txt`
- Seeds new population with this agent and variations
- Continues evolution from improved baseline

## Project Structure

```
Dino_optimization_GA/
├── README.md                    # This file
├── obstacles.json               # Fixed obstacle configuration (45 obstacles)
├── agent_best.txt               # Best evolved genome (created after training)
├── fitness_plot.png             # Fitness progression visualization
└── dino_evolution/
    ├── requirements.txt         # Python dependencies
    ├── run_evolution.py         # Training script
    ├── visualize_agent.py       # Visualization script
    ├── algorithm/
    │   ├── selection.py         # Selection operators
    │   ├── crossover.py         # Crossover operators
    │   ├── mutation.py          # Mutation operator
    │   └── evolution.py         # Main GA implementation
    └── dino/
        ├── game.py              # Game engine and fitness computation
        ├── agent.py             # Scripted agent implementation
        └── visualizer.py        # Pygame visualization
```

## Results

The evolved agent successfully navigates all 45 obstacles with optimal timing. The genetic algorithm demonstrates effective optimization of sequential decision-making through evolutionary computation.

### Best Agent Performance

The best evolved genome consists of 45 optimized jump distances:

```
[83, 122, 81, 59, 102, 114, 89, 121, 73, 94, 68, 62, 73, 79, 100, 90, 
 123, 113, 109, 95, 103, 117, 61, 93, 128, 89, 70, 98, 79, 112, 86, 117, 
 74, 77, 82, 74, 67, 59, 98, 87, 96, 122, 117, 105, 60]
```

### Training Progress

The fitness progression plot shows convergence to optimal strategy:

![Fitness Progression](fitness_plot.png)

*Figure: Evolution of fitness across generations. Blue line shows best fitness per generation, orange line shows average population fitness.*

Key observations:
- Rapid initial improvement in early generations
- Convergence to near-optimal solution
- Elitism ensures monotonic improvement of best fitness
- Population diversity maintained through mutation

## Implementation Details

### Decision Logic

The agent's decision-making process:

1. Identify next upcoming obstacle `i`
2. Calculate distance `d` to obstacle
3. If `d ≤ gene[i]` and agent is on ground and hasn't jumped for this obstacle:
   - Execute JUMP action
4. Otherwise: NO_OP

### Game Mechanics

- **Dino position**: Fixed at x = 100 pixels
- **Obstacles**: Move leftward at constant speed
- **Physics**:
  - Gravity: 1.0 units/frame²
  - Jump velocity: 18 units/frame
  - Ground level: y = 0
- **Collision detection**: AABB (Axis-Aligned Bounding Box)

### Obstacle Configuration

All 45 obstacles are predefined in `obstacles.json`:
- **x-position**: Ranges from 600 to 16,500 pixels
- **width**: Constant 40 pixels
- **height**: Varies from 23 to 73 pixels

The fixed configuration ensures:
- Fair comparison across individuals and generations
- Reproducible results
- Deterministic evaluation

## Success Criteria

For optimal performance, the evolved agent should:
- Successfully clear all 45 obstacles without collision
- Minimize unnecessary jumps
- Demonstrate consistent performance across multiple evaluations
- Show fitness improvement over generations

## Technical Highlights

1. **Custom Genome Encoding**: Direct mapping from genes to actions enables interpretable solutions
2. **Adaptive Population Seeding**: Resume capability allows incremental improvement
3. **Multi-Objective Fitness**: Balances success, survival, and efficiency
4. **Configurable GA Parameters**: Flexible experimentation with different operator combinations
5. **Visual Feedback**: Real-time visualization aids in understanding learned behaviors

## License

This project is part of a Computational Intelligence course assignment.

## Acknowledgments

- Inspired by Chrome's offline Dino game
- Implements classical genetic algorithm techniques
- Built with Python, pygame, numpy, and matplotlib
