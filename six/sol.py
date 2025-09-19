import copy


def get_grid():
    with open("/home/alexandros/dev/repos/AoC24/six/input.txt", "r") as f:
        return list(map(lambda x : list(x.strip()), f.readlines()))


class Agent():


    def __init__(self, grid):
        self.grid = grid
        self.num_cols = len(grid[0])
        self.num_rows = len(grid)
        self.position = None
        self.starting_position = None
        self.unique_spots = set()
        self.blockers = set()
        self.loop = False
        self.normal = False

        for i, row in enumerate(self.grid):
            for j, c in enumerate(row):
                if c == '^':
                    self.starting_position = (i, j)
                    self.position = (i, j)
                    break

    def go_up(self):
        i = self.position[0]
        j = self.position[1]
        while i >= 0 and self.grid[i][j] != '#':
            self.unique_spots.add((i, j))
            if 'u' in self.grid[i][j]:
                self.loop = True
            self.grid[i][j] += 'u'
            i -= 1
        self.position= (i + 1), j

    def go_down(self):
        i = self.position[0]
        j = self.position[1]
        while i < self.num_rows and self.grid[i][j] != '#':
            self.unique_spots.add((i, j))
            if 'v' in self.grid[i][j]:
                self.loop = True
            self.grid[i][j] += 'v'
            i += 1
        self.position= (i - 1), j

    def go_right(self):
        j = self.position[1]
        i = self.position[0]
        while j < self.num_cols and self.grid[i][j] != '#':
            self.unique_spots.add((i, j))
            if '>' in self.grid[i][j]:
                self.loop = True
            self.grid[i][j] += '>'
            j += 1
        self.position = (i, j - 1)

    def go_left(self):
        j = self.position[1]
        i = self.position[0]
        while j >= 0 and self.grid[i][j] != '#':
            self.unique_spots.add((i, j))
            if '<' in self.grid[i][j]:
                self.loop = True
            self.grid[i][j] += '<'
            j -= 1
        self.position = (i, j + 1) 
    
    def walk(self):
        move_order = [self.go_up, self.go_right, self.go_down, self.go_left]
        self.position = self.starting_position

        index = 0
        while \
            self.position[0] not in [0, self.num_rows-1] and \
            self.position[1] not in [0, self.num_cols-1] and \
            self.loop == False:
                self.unique_spots.add(self.position)
                move_order[index]()
                index = (index + 1) % 4
        if not self.loop:
            self.normal = True
        


def part2():
    main_grid = get_grid()
    nrows = len(main_grid)
    ncols = len(main_grid[0])
    n_obstacles = 0

    for i in range(nrows):
        for j in range(ncols):
            grid = copy.deepcopy(main_grid)
            if grid[i][j] == '^':
                continue
            grid[i][j] = '#'
            agent = Agent(grid=grid)
            agent.walk()

            if agent.loop == True:
                n_obstacles += 1
    print(f"{n_obstacles=}")



def part1():
    grid = get_grid()
    agent = Agent(grid=grid)
    agent.walk()
    n_unique_spots = len(agent.unique_spots)
    print(f"{n_unique_spots=}")


if __name__ == "__main__":
    part1()
    part2()