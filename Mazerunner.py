#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Mon Dec  7 14:21:30 2026

@author: lauraprangsma
"""
import numpy as np
from maze_env import make_maze, plot_maze

# path = np.array([[3, 3], [2, 3], [1, 3], [1, 2], [1, 1], [2, 1],
# [3, 1], [4, 1], [5, 1], [5, 2], [5, 3], [6, 3],])


n=55
i = 0
j = 0
end = [0,0]
maze, start = make_maze(n, seed=12345)

for i in range(n-1):
    if maze[0,i] == False:
        end = [0,i]
    if maze[i, 0] == False:
        end = [i, 0]
    if maze[i,n-1] == False:
        end = [i, n-1]
    if maze[n-1, i] == False:
        end = [n-1, i]

def has_visited(pt, previous_path):
    """
    Checks if the path of already visted this space to prevent loops

    Parameters
    ----------
    pt : array
        The space to which we can travel from our current position
    previous_path : list
        A list of a spaces that have already been visited.

    Returns
    -------
    bool
    Returns whether or not we have already visited the path to prevent loops.
    """
    for j in previous_path:
        if j[0] == pt[0] and j[1] == pt[1]:
            return True
    return False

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

# def valid_path(start):
def way_out(maze, previous_path, shortest_path_length):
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
    if len(previous_path) >= shortest_path_length:
        return None
    current = previous_path[-1]
    current_row, current_col = current
    #are we at an exit
    if current[0] == end[0] and current[1] == end[1]:
        return previous_path
    results = []
    #can we go up
    if maze[current_row - 1, current_col] == False:  #Checks if the space above the current position is a wall
        pt = np.array([current_row -1, current_col])
        if has_visited(pt, previous_path) == False: #Checks wheter or not the space has already been visited
            new_path = previous_path.copy()
            new_path.append(pt.tolist())  #Records the move to a new space
            result = way_out(maze, new_path, shortest_path_length) #
            if result != None:
                results.append(result)
                shortest_path_length = min(shortest_path_length, len(result))
            
    #can we down
    if maze[current_row + 1, current_col] == False:
        pt = np.array([current_row + 1, current_col])
        if has_visited(pt, previous_path) == False:
            new_path = previous_path.copy()
            new_path.append(pt.tolist())
            result = way_out(maze, new_path, shortest_path_length)
            if result != None:
                results.append(result)
                shortest_path_length = min(shortest_path_length, len(result))
    
    #can we go left
    if maze[current_row, current_col - 1] == False:
        pt = np.array([current_row , current_col - 1])
        if has_visited(pt, previous_path) == False:
            new_path = previous_path.copy()
            new_path.append(pt.tolist())
            result = way_out(maze, new_path, shortest_path_length)
            if result != None:
                results.append(result)
                shortest_path_length = min(shortest_path_length, len(result))
   
    #can we go right
    if maze[current_row , current_col + 1] == False:
        pt = np.array([current_row , current_col + 1])
        if has_visited(pt, previous_path) == False:
            new_path = previous_path.copy()
            new_path.append(pt.tolist())
            result = way_out(maze, new_path, shortest_path_length)
            if result != None:
                results.append(result)
                shortest_path_length = min(shortest_path_length, len(result))
    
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

print(end)
# valid_path(start)
shortest = way_out(maze,[start.tolist()], ((n-2) * (n - 2) + 1))
# #fig = plot_maze(maze,start)
# print(shortest)
plot_maze(maze, start, path=np.asarray(shortest))

#move in the directions of the end point if square is true moves in the next best direction

l = [start.tolist()]
pt = np.array([start[0], start[1]])
print(has_visited(pt,l))
print(l)
