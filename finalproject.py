import heapq
import time

initial_state = (tuple(range(3, 0, -1)), (), ())
goal_state = ((), (), tuple(range(3, 0, -1)))

class Node:
    def __init__(self, state, parent=None, action=None, g=0, h=0):
        self.state = state
        self.parent = parent
        self.action = action
        self.g = g 
        self.h = h
        self.f = g+h # f is the frontier which takes the g value and the h value

    def __lt__(self, other):
        return self.f < other.f

def print_tiles(tile):
    max_height = max(len(peg) for peg in tile) # finds the tallest peg by finding where it is in current state
    pegs = [list(peg) for peg in tile] # turns it into a list to make it mutable

    for peg in pegs:
        while len(peg) < max_height:
            peg.insert(0, " ")
    
    for i in range(max_height-1, -1, -1):
        for peg in pegs:
            disk = peg[i]
            print(f"{str(disk):^3}", end=" ")
        print()
    
    print("--- " * len(tile))
    print(" I   M   G")
    print()
    print()
    print()

def admissable_heuristic(state, goal):
    cog = 0
    for peg_i, peg in enumerate(state):
        for disk in peg:
            if disk not in goal[peg_i]:
                cog += 1
    return cog

def inadmissable_heuristic(state, goal):
    cog = 0
    for peg_i, peg in enumerate(state):
        if peg_i >= len(goal):
            cog += sum(disk_count * 2 for disk in peg)
            continue

        for disk in peg:
            if disk not in goal[peg_i]:
                cog += disk * 2
    return cog

def backtrack_solution(node):
    path = [] # this list stores actions and states which led to solution
    while node.parent is not None:
# if the node has a parent it will append to the list the potential solution
        path.append((node.action, node.state))
        node = node.parent
    path.reverse()
    return path


def child_state(state, action):
    source, destination = (action)
    new_state = [list(peg) for peg in state]
    disk = new_state[source].pop()
    new_state[destination].append(disk)
    result = tuple(tuple(peg) for peg in new_state)
    return result

def actions(state):
    valid_actions = []
    for source in range(3):
        if not state[source]:
            continue
        for destination in range(3):
            if source == destination:
                continue
            if not state[destination] or state[source][-1] < state[destination][-1]:
                valid_actions.append((source, destination))
    return valid_actions

def a_star_algorithm(initial_state, goal_state, heuristic):
    initial_state = Node(state=initial_state, g=0, h=heuristic(initial_state, goal_state))
    frontier = []
    heapq.heappush(frontier, (initial_state.f, initial_state))
    explored = set()
    nodes_explored = 0

    start_time = time.time()

    while frontier:
        _, current_node = heapq.heappop(frontier)
        nodes_explored += 1

        if current_node.state == goal_state:
            end_time = time.time()
            time_taken = end_time - start_time
            return backtrack_solution(current_node), time_taken, nodes_explored
        explored.add(current_node.state)

        for action in actions(current_node.state):
            new_state = child_state(current_node.state, action)

            if new_state in explored:
                continue

            g = current_node.g + 1
            h = heuristic(new_state, goal_state)
            child_node = Node(state=new_state, parent=current_node, action=action, g=g, h=h)

            for i, (_, existing_node) in enumerate(frontier):
                if existing_node.state == new_state:
                    if child_node.g < existing_node.g:
                        frontier[i] = (child_node.f, child_node)
                        heapq.heapify(frontier)
                    break
            else:
                heapq.heappush(frontier, (child_node.f, child_node))
    
    end_time = time.time()
    time_taken = end_time - start_time
    return None, time_taken, nodes_explored

print("Initial State: ")
print_tiles(initial_state)

solution, time_taken, nodes_expanded = a_star_algorithm(initial_state, goal_state, admissable_heuristic)
if solution:
    print("Solution Steps:")
    for step, (move, state) in enumerate(solution):
        print_tiles(state)
    print(f"Solution found in: {time_taken:.4} seconds")
    print(f"Nodes expanded: {nodes_expanded}")
    print(f"Number of moves: {len(solution)}")
else:
    print("No solution found")

print()
print("Inadmissible heuristic next...")
print()

solution, elapsed_time, nodes_expanded = a_star_algorithm(initial_state, goal_state, inadmissable_heuristic)
if solution:
    print("Solution Steps:")
    for step, (move, state) in enumerate(solution):
        print_tiles(state)
    print(f"Solution found in: {elapsed_time:.4} seconds")
    print(f"Nodes expanded: {nodes_expanded}")
    print(f"Number of moves: {len(solution)}")
else:
    print("No solution found")

max_time = 600
disk_count = 3
time_exceeded = False

while not time_exceeded:
    print(f"Testing with {disk_count} disks...")
    initial_state = (tuple(range(disk_count, 0, -1)), (), ())
    goal_state = ((), (), tuple(range(disk_count, 0, -1)))

    _, time_taken_admissible, _ = a_star_algorithm(initial_state, goal_state, admissable_heuristic)
    print(f"Admissible heuristic time: {time_taken_admissible:.4f} seconds")

    if time_taken_admissible >= max_time:
        print(f"Admissible heuristic exceeded 10 minutes with {disk_count} disks.")
        time_exceeded = True
        break

    _, time_taken_inadmissible, _ = a_star_algorithm(initial_state, goal_state, inadmissable_heuristic)
    print(f"Inadmissible heuristic time: {time_taken_inadmissible:.4f} seconds")

    if time_taken_inadmissible >= max_time:
        print(f"Inadmissible heuristic exceeded 10 minutes with {disk_count} disks.")
        time_exceeded = True
        break

    disk_count += 1
    print("\n" + "--" * 25)
