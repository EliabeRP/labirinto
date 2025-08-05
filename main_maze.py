import time
from maze import Maze

def game():
    maze = Maze()
    maze.load_from_csv('labirinto1.txt')
    maze.init_player()                   
    maze.run()                           

    time.sleep(1)

    stack = []

    start = maze.get_init_pos_player()

    stack.append(start)

    visited = set()
    visited.add(start)

    while stack:
        current = stack.pop()

        if maze.find_prize(current):
            print("Prêmio encontrado!")
            maze.mov_player(current)
            return True

        maze.mov_player(current)
        time.sleep(0.02)

        x, y = current
        neighbors = [(x-1, y), (x+1, y), (x, y-1), (x, y+1)]
        for nx, ny in neighbors:
            if (0 <= nx < maze.M.shape[0]) and (0 <= ny < maze.M.shape[1]):
                new_pos = (nx, ny)
                if new_pos not in visited and maze.is_free(new_pos):
                    stack.append(new_pos)
                    visited.add(new_pos)

    print("Caminho até o prêmio não encontrado.")
    return False

if __name__ == "__main__":
    game()
