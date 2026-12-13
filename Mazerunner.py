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


n=101
i = 0
j = 0
maze, start = make_maze(n, seed=12345)

#Looks for the exit of the maze, by looking for the 1 point in the outer ring that is not a wall
for i in range(n-1):
    if maze[0,i] == False:
        end = [0,i]
    if maze[i, 0] == False:
        end = [i, 0]
    if maze[i,n-1] == False:
        end = [i, n-1]
    if maze[n-1, i] == False:
        end = [n-1, i]

print(end)

def exists_in_paths(paths, pt):
    """
    Checks if the new current point has already been visited. To stop loops and stop the way_out function when a space has already been visited

    Parameters
    ----------
    paths : list
        All paths that the way_out function tries. 
    pt : tuple
        The new point the way out function tries to visit

    Returns
    -------
    bool
        False = the space has not been visited before. True = the space has been visited before.
    """
    for path in paths:      #checks all possible paths
        for x in path:      #checks a point in on of the paths
            if pt == x:     #checks if the point we want to visit is already in a path
                return True
    return False

def way_out(maze, start):
    """
    Finds the shortest path to the exit of the maze. By 

    Parameters
    ----------
    maze : array of bool
        The array that describes what the maze looks like 
    start : array of int64
        The starting position of the maze

    Returns
    -------
    list
        Returns the shortest path from the start to the exit
    """
    partial_paths = [[start]]                    #a list to report all previously visited spaces
    directions = [(-1,0), (1,0), (0,-1), (0,1)]  #directions to go up, down, left or right
    steps = 1                                    
    while True:
        extended_paths = []
        for partial_path in partial_paths:
            current_pt = partial_path[-1]       #selects the current space
            current_row, current_col = current_pt
            if current_row == end[0] and current_col == end[1]:  #if the function has reached the exit the function stops
                return partial_path
            for dr, dc in directions:
                new_row = current_row + dr #goes one space up, down, left and right
                new_col = current_col + dc
                if maze[new_row, new_col] == False:  #Checks if the space above the current position is a wall
                    pt = (new_row, new_col)
                    if exists_in_paths(extended_paths, pt) == False:   #Checks if the space has already been visited
                        new_path = partial_path.copy() #creates a new copy of the previous path to prevent spaces to get overwritten
                        new_path.append(pt) #puts the new path in the list of previous paths
                        extended_paths.append(new_path) #puts the new path in the list of all paths
        partial_paths = extended_paths
        print(steps, len(partial_paths)) #shows that the code is still running
        steps = steps + 1

start_tuple = (int(start[0]), int(start[1])) #puts the start in the correct form
shortest = way_out(maze, start_tuple) #computes the shortest path

plot_maze(maze, start, path=np.asarray(shortest)) #plots the maze

#assignment 1

# for i in range(n-1):
#     if maze[0,i] == False:
#         end = [0,i]
#     if maze[i, 0] == False:
#         end = [i, 0]
#     if maze[i,n-1] == False:
#         end = [i, n-1]
#     if maze[n-1, i] == False:
#         end = [n-1, i]
        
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

#assignment 2
# It explores all possible locations it can explore.
# It creates a list of all location it has already visited. And checks if the new location has already been visited.
# It looks for the exit by looking for the only false location in the outer ring of the maze.
# it does not choose between them it keeps looking in all possible locations for all possible paths.
# it aims to find the shortest path. By having the code take one step in every possible directions for a paths and excluding the locations that have already been visited. When it finds the exit it is automatically the shortest path.

#assignment 3 Pseudocode
# Function way_out
# path starts at start
# can move one space to the right, left, up, and down
# while loop
# empty path 
# current position is the last recorded position in the path
# check if the path has reached the end
# use directions to check all possible moves from the current position
# check if one of the moves is a wall
# check if the space has already been visited before
# put the new coordinate in the path

#assignment 4 Implementation
#n=7, seed = 12345
#n=7, seed = None 2x
#n=15, seed = None 2x
#n=45, seed = None 2x
#n=75, seed = 12345, 12344
#n=101, seed = 12345, 12344




