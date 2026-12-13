# -*- coding: utf-8 -*-
"""
Created on Sun Dec 13 14:34:08 2026

@author: rensk
"""



import numpy as np
import time
from maze_env import make_maze, plot_maze
import matplotlib.pyplot as plt

# path = np.array([[3, 3], [2, 3], [1, 3], [1, 2], [1, 1], [2, 1],
# [3, 1], [4, 1], [5, 1], [5, 2], [5, 3], [6, 3],])



def find_shortest_list(lists):
    """
    Finds the shortest path of all possible paths to complete the maze.

    Parameters
    ----------
    lists : list
        A list of all possible paths to complete the maze

    Returns
    -------
    shortest : list
        The shortest path of all possible paths
    """
    if not lists:
        return None

    shortest = lists[0]
    for sublist in lists[1:]:
        if len(sublist) < len(shortest):
            shortest = sublist

    return shortest

def exists_in_paths(paths, pt):
    for path in paths:
        for x in path:
            if pt == x:
                return True
    return False

def way_out(maze, start):
    partial_paths = [[start]]
    directions = [(-1,0), (1,0), (0,-1), (0,1)]
    steps = 1
    while True:
        extended_paths = []
        for partial_path in partial_paths:
            current_pt = partial_path[-1]
            current_row, current_col = current_pt
            if current_row == end[0] and current_col == end[1]:
                return partial_path
            for dr, dc in directions:
                new_row = current_row + dr
                new_col = current_col + dc
                if maze[new_row, new_col] == False:  #Checks if the space above the current position is a wall
                    pt = (new_row, new_col)
                    if exists_in_paths(extended_paths, pt) == False:   
                        new_path = partial_path.copy()
                        new_path.append(pt)
                        extended_paths.append(new_path)
        partial_paths = extended_paths
        print(steps, len(partial_paths))
        steps = steps + 1

            

# def valid_path(start):
def way_out_recursive(maze, previous_path, best, visited):
    """
    Finds all path that complete the maze without loops, and then finds the shortest among all paths.

    Parameters
    ----------
    maze : array of bool
        An array that shows where there are walls (True) and where there can be a path (False)
    previous_path : list
        A list of a spaces that have already been visited.

    Returns
    -------
    Result: list
        The shortest path to complete the maze
    """
    if len(previous_path) >= ((n-2)*(n-2) + 1):
        return None
    if best["length"] != None and len(previous_path) >= best["length"]:
        return None
    current = previous_path[-1]
    current_row, current_col = current
    #are we at an exit
    if current[0] == end[0] and current[1] == end[1]:
        best["length"] = len(previous_path)
        return previous_path.copy()
    results = []
    
    directions = [(-1,0), (1,0), (0,-1), (0,1)]
    for dr, dc in directions:
        new_row = current_row + dr
        new_col = current_col + dc
        if maze[new_row, new_col] == False:  #Checks if the space above the current position is a wall
            pt = (new_row, new_col)
            if pt not in visited: #Checks wheter or not the space has already been visited
                visited.add(pt)
                previous_path.append(pt)  #Records the move to a new space
                result = way_out(maze, previous_path, best, visited) #
                if result != None:
                    results.append(result)
                previous_path.pop()
                visited.remove(pt)
            

                
    
    #find the shortest path
    result = find_shortest_list(results)
    if result != None:
        print(current, len(previous_path), result[-1])
    return result
        

    # if path[0,0]==start[0] and path[0,1] == start[1]:
    #     print("starts at start")
    # else:
    #     print("does not start at start")
    # for p in path:
    #     if maze[tuple(p)] == False:
    #         print("valid path")
    #     else:
    #         print("invalid path")
    # for i in range(1, len(path)):
    #     if np.linalg.norm(path[i] - path[i - 1]) == 1:
    #         print("valid")
    # else:
    #     print("invalid step")


# if end[0]==end[0] and end[1]==end[1]:
#     print("ends at the exit")


# valid_path(start)
mean_times = []
n_values = []
for n in range(7,15,2):
    times = []
    for r in range(0,30):
        
        
        i = 0
        j = 0
        end = [0,0]
        maze, start = make_maze(n, seed=None)

        for i in range(n-1):
            if maze[0,i] == False:
                end = [0,i]
            if maze[i, 0] == False:
                end = [i, 0]
            if maze[i,n-1] == False:
                end = [i, n-1]
            if maze[n-1, i] == False:
                end = [n-1, i]
                start_time = time.perf_counter()
        print(end)
        start_tuple = (int(start[0]), int(start[1]))
        shortest = way_out(maze, start_tuple)
    # #fig = plot_maze(maze,start)
# print(shortest)
#plot_maze(maze, start, path=np.asarray(shortest))
        end_time = time.perf_counter()
        elapsed = end_time-start_time
        print(f"Execution time: {elapsed:.6f} seconds")
        times.append(elapsed)
    
        
    mean_times.append(np.mean(times))
    n_values.append(n)    
        #plot_maze(maze, start, path=np.asarray(shortest))
    print(mean_times)
#move in the directions of the end point if square is true moves in the next best direction
plt.loglog(n_values,mean_times)
#move in the directions of the end point if square is true moves in the next best direction

n=1000000
t = 1.5e-8 * n**5.3
print(t)

