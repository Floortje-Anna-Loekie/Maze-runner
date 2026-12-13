#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Mon Dec  7 14:21:30 2026

@author: lauraprangsma
"""
import numpy as np
from maze_env import make_maze, plot_maze

path = np.array([[3, 3], [2, 3], [1, 3], [1, 2], [1, 1], [2, 1],
[3, 1], [4, 1], [5, 1], [5, 2], [5, 3], [6, 3],])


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

# def valid_path(start):
    

    if path[0,0]==start[0] and path[0,1] == start[1]:
        print("starts at start")
    else:
        print("does not start at start")
    for p in path:
        if maze[tuple(p)] == False:
            print("valid path")
        else:
            print("invalid path")
    for i in range(1, len(path)):
        if np.linalg.norm(path[i] - path[i - 1]) == 1:
            print("valid step")
    else:
        print("invalid step")


# if end[0]==end[0] and end[1]==end[1]:
#     print("ends at the exit")

print(end)
# valid_path(start)


plot_maze(maze, start, path=path)

#bepaal de uitgang
#kijk in de plekken waar maze = false
#for i in maze:
    #if maze == false:
        #possible path = possible path + die waarde van maze 

#beweeg in de richting van de uitgang

#voeg toe aan array met geweest
#if maze = true en de rest ook true
#ga terug naar het punt waar niet het geval
# herhaal dit tot de uitgang


