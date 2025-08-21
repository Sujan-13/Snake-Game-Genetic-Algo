    import pygame
    import random

    # Game settings
    BLOCK_SIZE = 20
    WIDTH = 400
    HEIGHT = 400
    WHITE = (255, 255, 255)
    BLACK = (0, 0, 0)
    RED = (255, 0, 0)
    GREEN = (0, 255, 0)

    class SnakeGame:
        def __init__(self):
            pygame.init()
            self.display = pygame.display.set_mode((WIDTH, HEIGHT))
            pygame.display.set_caption("Snake Game")
            self.clock = pygame.time.Clock()
            self.reset()

        def reset(self):
            self.snake = [[100, 100]]
            self.direction = random.choice([[0,20],[0,-20],[20,0],[-20,0]])
            self.spawn_food()
            self.score = 0
            self.frame = 0
            self.dead = False

        def spawn_food(self):
            self.food = [random.randrange(0, WIDTH, BLOCK_SIZE),
                        random.randrange(0, HEIGHT, BLOCK_SIZE)]
            while self.food in self.snake:
                self.food = [random.randrange(0, WIDTH, BLOCK_SIZE),
                            random.randrange(0, HEIGHT, BLOCK_SIZE)]

        def move(self):
            head = [self.snake[0][0] + self.direction[0], self.snake[0][1] + self.direction[1]]
            # Check collisions
            if (head in self.snake) or head[0] < 0 or head[0] >= WIDTH or head[1] < 0 or head[1] >= HEIGHT:
                self.dead = True
                return
            self.snake.insert(0, head)
            if head == self.food:
                self.score += 1
                self.spawn_food()
            else:
                self.snake.pop()

        def set_direction(self, new_direction):
            # Prevent reversing
            if new_direction[0] != -self.direction[0] or new_direction[1] != -self.direction[1]:
                self.direction = new_direction

        def update_ui(self):
            self.display.fill(BLACK)
            for block in self.snake:
                pygame.draw.rect(self.display, GREEN, pygame.Rect(block[0], block[1], BLOCK_SIZE, BLOCK_SIZE))
            pygame.draw.rect(self.display, RED, pygame.Rect(self.food[0], self.food[1], BLOCK_SIZE, BLOCK_SIZE))
            pygame.display.flip()
            self.clock.tick(10)

        def get_state(self):
            head = self.snake[0]
            dir_x, dir_y = self.direction
            
            # Danger straight, right, left
            danger_straight = self._is_danger([head[0] + dir_x, head[1] + dir_y])
            danger_right = self._is_danger([head[0] + dir_y, head[1] - dir_x])
            danger_left = self._is_danger([head[0] - dir_y, head[1] + dir_x])
            
            # Food direction normalized
            food_dir_x = 1 if self.food[0] > head[0] else (-1 if self.food[0] < head[0] else 0)
            food_dir_y = 1 if self.food[1] > head[1] else (-1 if self.food[1] < head[1] else 0)
            
            # Current movement direction
            move_dir_x = dir_x // 20
            move_dir_y = dir_y // 20
            
            return [int(danger_straight), int(danger_right), int(danger_left), move_dir_x, move_dir_y, food_dir_x, food_dir_y]

        def _is_danger(self, point):
            return (point in self.snake) or point[0] < 0 or point[0] >= WIDTH or point[1] < 0 or point[1] >= HEIGHT
