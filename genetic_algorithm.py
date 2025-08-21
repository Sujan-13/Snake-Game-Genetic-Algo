import numpy as np
import random

MUTATION_RATE = 0.1

class SnakeAI:
    def __init__(self):
        self.input_size = 7
        self.hidden_size = 6
        self.output_size = 4
        self.w1 = np.random.randn(self.hidden_size, self.input_size)
        self.w2 = np.random.randn(self.output_size, self.hidden_size)
        self.fitness = 0

    def forward(self, inputs):
        z1 = np.dot(self.w1, inputs)
        a1 = np.tanh(z1)
        z2 = np.dot(self.w2, a1)
        return z2

    def decide(self, state, current_direction):
        output = self.forward(state)
        move_order = np.argsort(output)[::-1]
        for move in move_order:
            new_dir = {0:[0,-20],1:[0,20],2:[-20,0],3:[20,0]}[move]
            if new_dir[0] != -current_direction[0] or new_dir[1] != -current_direction[1]:
                return move
        return 0

    def mutate(self):
        for w in [self.w1, self.w2]:
            mutation_mask = np.random.rand(*w.shape) < MUTATION_RATE
            w += mutation_mask * np.random.randn(*w.shape)

def crossover(parent1, parent2):
    child = SnakeAI()
    for attr in ['w1','w2']:
        w1 = getattr(parent1, attr)
        w2 = getattr(parent2, attr)
        mask = np.random.rand(*w1.shape) < 0.5
        setattr(child, attr, np.where(mask, w1, w2))
    return child

def next_generation(old_population):
    sorted_pop = sorted(old_population, key=lambda x: x.fitness, reverse=True)
    new_pop = []
    new_pop.extend([sorted_pop[0], sorted_pop[1]])
    while len(new_pop) < len(old_population):
        p1, p2 = random.choices(sorted_pop[:5], k=2)
        child = crossover(p1, p2)
        child.mutate()
        new_pop.append(child)
    return new_pop
