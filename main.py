import pygame
from snake_game import SnakeGame
from genetic_algorithm import SnakeAI, next_generation

POPULATION_SIZE = 100
GENERATIONS = 10
MAX_STEPS = 70  # limit steps per snake for demo

MOVE_MAPPING = {
    0: [0, -20],
    1: [0, 20],
    2: [-20, 0],
    3: [20, 0]
}

def play_snake(ai, visual=True):
    game = SnakeGame()
    steps = 0
    while not game.dead and steps < MAX_STEPS:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                exit()
        state = game.get_state()
        move = ai.decide(state, game.direction)
        game.set_direction(MOVE_MAPPING[move])
        game.move()
        if visual:
            game.update_ui()
        steps += 1
    ai.fitness = game.score * 100 + steps
    return game.score

def main():
    population = [SnakeAI() for _ in range(POPULATION_SIZE)]
    
    for gen in range(GENERATIONS):
        # Evaluate population without showing visuals
        for ai in population:
            play_snake(ai, visual=False)
        
        # Show best snake of this generation
        best_ai = max(population, key=lambda x: x.fitness)
        print(f"Generation {gen+1} best fitness: {best_ai.fitness}")
        play_snake(best_ai, visual=True)
        
        # Evolve population
        population = next_generation(population)
    
    # Final best snake
    final_best = max(population, key=lambda x: x.fitness)
    print(f"Final best snake fitness: {final_best.fitness}")
    print("Showing final best snake...")
    play_snake(final_best, visual=True)
    pygame.quit()

if __name__ == "__main__":
    main()
