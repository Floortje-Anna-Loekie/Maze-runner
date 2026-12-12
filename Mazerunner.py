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


n=7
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
    for j in previous_path:
        if j[0] == pt[0] and j[1] == pt[1]:
            return True
    return False

def find_shortest_list(lists):
    if not lists:
        return None

    shortest = lists[0]
    for sublist in lists[1:]:
        if len(sublist) < len(shortest):
            shortest = sublist

    return shortest

# def valid_path(start):
def way_out(maze, previous_path):
    current = previous_path[-1]
    current_row, current_col = current
    #are we at an exit
    if current[0] == end[0] and current[1] == end[1]:
        return previous_path
    results = []
    #can we go up
    if maze[current_row - 1, current_col] == False:
        pt = np.array([current_row -1, current_col])
        if has_visited(pt, previous_path) == False:
            new_path = previous_path.copy()
            new_path.append(pt.tolist())
            result = way_out(maze, new_path)
            if result != None:
                results.append(result)
            
    #can we down
    if maze[current_row + 1, current_col] == False:
        pt = np.array([current_row + 1, current_col])
        if has_visited(pt, previous_path) == False:
            new_path = previous_path.copy()
            new_path.append(pt.tolist())
            result = way_out(maze, new_path)
            if result != None:
                results.append(result)
    
    #can we go left
    if maze[current_row, current_col - 1] == False:
        pt = np.array([current_row , current_col - 1])
        if has_visited(pt, previous_path) == False:
            new_path = previous_path.copy()
            new_path.append(pt.tolist())
            result = way_out(maze, new_path)
            if result != None:
                results.append(result)
   
    #can we go right
    if maze[current_row , current_col + 1] == False:
        pt = np.array([current_row , current_col + 1])
        if has_visited(pt, previous_path) == False:
            new_path = previous_path.copy()
            new_path.append(pt.tolist())
            result = way_out(maze, new_path)
            if result != None:
                results.append(result)
    
    #find the shortest path
    result = find_shortest_list(results)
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
shortest = way_out(maze,[start.tolist()])
#fig = plot_maze(maze,start)
print(shortest)
plot_maze(maze, start, path=np.asarray(shortest))

#move in the directions of the end point if square is true moves in the next best direction


