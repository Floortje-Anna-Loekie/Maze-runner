# -*- coding: utf-8 -*-
"""
Created on Sun Dec 13 14:20:39 2026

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

# def valid_path(start):
def way_out(maze, previous_path, best, visited):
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
    #can we go up
    if maze[current_row - 1, current_col] == False:  #Checks if the space above the current position is a wall
        pt = (current_row -1, current_col)
        if pt not in visited: #Checks wheter or not the space has already been visited
            visited.add(pt)
            previous_path.append(pt)  #Records the move to a new space
            result = way_out(maze, previous_path, best, visited) #
            if result != None:
                results.append(result)
            previous_path.pop()
            visited.remove(pt)
            
    #can we go down
    if maze[current_row + 1, current_col] == False:
        pt = (current_row + 1, current_col)
        if pt not in visited:
            visited.add(pt)
            previous_path.append(pt)
            result = way_out(maze, previous_path, best, visited)
            if result != None:
                results.append(result)
            previous_path.pop() 
            visited.remove(pt)
                
    
    #can we go left
    if maze[current_row, current_col - 1] == False:
        pt = (current_row , current_col - 1)
        if pt not in visited:
            visited.add(pt)
            previous_path.append(pt)
            result = way_out(maze, previous_path, best, visited)
            if result != None:
                results.append(result)
            previous_path.pop()
            visited.remove(pt)
               
   
    #can we go right
    if maze[current_row , current_col + 1] == False:
        pt = (current_row , current_col + 1)
        if pt not in visited:
            visited.add(pt)
            previous_path.append(pt)
            result = way_out(maze, previous_path, best, visited)
            if result != None:
                results.append(result)
            previous_path.pop()
            visited.remove(pt)
                
    
    #find the shortest path
    result = find_shortest_list(results)
    #if result != None:
        #print(current, len(previous_path), result[-1])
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

mean_times = [] # empty lists for appending
n_values = []
for n in range(7,15,2): #makes different mazes in a range
    times = []
    for r in range(0,30):#repeats for every maze 30 times
        i = 0
        j = 0
        end = [0,0]
        
        maze, start = make_maze(n, seed=None)
    
    
    
        for i in range(n-1): #finds the exit of the maze
            if maze[0,i] == False:
                end = [0,i]
            if maze[i, 0] == False:
                end = [i, 0]
            if maze[i,n-1] == False:
                end = [i, n-1]
            if maze[n-1, i] == False:
                end = [n-1, i]
        
        start_time = time.perf_counter() # starts the time
        print(end)
        #execute the algorithm
        best = {"length": None} 
        
        start_tuple = (int(start[0]), int(start[1]))
        shortest = way_out(maze, [start_tuple], best, {start_tuple})
        
        end_time = time.perf_counter() #ends the time
        elapsed = end_time-start_time #calculates the elapsed time
        print(f"Execution time: {elapsed:.6f} seconds")
        times.append(elapsed)# adds it to an list
    
        
    mean_times.append(np.mean(times))#calculates the mean of the times in times and adds them to a list
    n_values.append(n)#puts the values of n in a list    
        #plot_maze(maze, start, path=np.asarray(shortest))
    print(mean_times)
#plotting on a loglog scale
plt.loglog(n_values,mean_times)
plt.xlabel("size of the maze")
plt.ylabel("Time(s)")
plt.grid(True)
n=1000000 #for last excersize  
t = 2.27e-10 * n**6.64 #calculated relation by hand
print(t)
