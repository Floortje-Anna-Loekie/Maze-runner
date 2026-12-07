#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Mon Dec  7 14:21:30 2026

@author: lauraprangsma
"""
import numpy as np
from maze_env import make_maze, plot_maze
#end, move
maze, start = make_maze(n=9, seed=None)

def valid_path(start):
    
    if start[0]==start[0] and start[1] == start[1]:
        print("starts at start")

valid_path(start)

fig = plot_maze(maze,start)