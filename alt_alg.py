# breadth first search

import time
from copy import deepcopy

no_of_tiles = 3
initial_state = [[3,2,1], [], []]
goal_state = [[], [], [3, 2, 1]]

class Node:
    def __init__(self, state, parent=None, action=None):
        self.state = state
        self.parent = parent
        self.action = action

def breadth_first_search(initial_state, goal_state):
    queue = []
    visited = set()
    parent = {}
    nodes_expanded = 0

    initial_state_tuple = tuple(map(tuple, initial_state))
    goal_state_tuple = tuple(map(tuple, goal_state))

    queue.append(initial_state)
    visited.add(initial_state_tuple)
    parent[initial_state_tuple] = None

    while queue:
        current_state = queue.pop(0)
        nodes_expanded += 1
        print_state(current_state)
        if tuple(map(tuple, current_state)) == goal_state_tuple:
            return reconstruct_path(parent, goal_state_tuple), nodes_expanded
        
        for move in get_valid_moves(current_state):
            next_state = apply_move(current_state, move)
            next_state_tuple = tuple(map(tuple, next_state))

            if next_state_tuple not in visited:
                queue.append(next_state)
                visited.add(next_state_tuple)
                parent[next_state_tuple] = tuple(map(tuple, current_state))
    return "No solution found", nodes_expanded

def print_state(state):
    max_height = max(len(peg) for peg in state)
    peg = ['1', '2', '3']
    for level in range(max_height, 0, -1):
        for peg in state:
            if len(peg) >= level:
                print(f"{peg[level-1]:^5}", end=" ")
            else:
                print("  |  ", end=" ")
        print()
    print("----- "*3)
    print("  1     2     3  ")
    print()
    print()
    print()

def get_valid_moves(state):
    moves = []
    for source_peg_i, source_peg in enumerate(state):
        if source_peg:
            for target_peg_index, target_peg in enumerate(state):
                if is_valid_move(source_peg, target_peg):
                    moves.append((source_peg_i, target_peg_index))
    return moves

def is_valid_move(source_peg, target_peg):
    if not source_peg:
        return False
    if not target_peg:
        return True
    return source_peg[-1] < target_peg[-1]

def apply_move(state, move):
    source, target = move
    new_state = deepcopy(state)
    disk = new_state[source].pop()
    new_state[target].append(disk)
    return new_state

def reconstruct_path(parent, goal_state_state):
    path = []
    state = goal_state_state
    while state is not None:
        path.append(state)
        state = parent[state]
    return path[::-1]

start_time = time.time()

solution, nodes_expanded = breadth_first_search(initial_state, goal_state)

end_time = time.time()
time_taken = end_time - start_time

if solution:
    print("Solution found.")
    for step in solution:
        print_state([list(peg) for peg in step])
else:
    print(solution)

print(f"Total Number of Nodes expanded: {nodes_expanded}")
print(f"Time taken to calculate: {time_taken:.4} seconds")
print(f"Number of moves: {len(solution)}")
