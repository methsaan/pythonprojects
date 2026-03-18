#! /usr/bin/python3

WIDTH=1000
HEIGHT=1000

MAZE_WIDTH=5
MAZE_HEIGHT=10

import random
import time

from tkinter import *
tk = Tk()
canvas = Canvas(tk, width=WIDTH, height=HEIGHT)
canvas.pack()

class Maze:
    def __init__(self, w, h):
        self.width = w
        self.height = h

        # Adjacency list representing adjacent squares with no wall in between.
        # 0 <= len(graph[(x, y)]) <= 4 for all (x, y).
        self.graph = {}
        for x in range(w):
            for y in range(h):
                self.graph[(x, y)] = []
    def setup(self):
        # Reset the maze connections
        # Post condition: <self.graph> contains no cycles of size == 4 to
        # prevent open (2x2)+ rectangles.
        pathNode = (0, 0)
        pathStartNode = pathNode

        # Available x-coordinates (spots with no connections) for each row
        # For example: For a 3x3 grid where (2,1), (0,1) and (2,2) have no
        #              connections, unvisited = [[], [0, 2], [2]].
        unvisited = [list(range(self.width)) for y in range(self.height)]

        # Set (0, 0) to taken
        unvisited[0] = list(range(1, self.width))
        pathLen = 1
        print("Unvisited:")
        for x in unvisited:
            print(x)
        time.sleep(2)

        while True:
            # All adjacent grid spots
            adjacent = []
            adjacent.append((pathNode[0] + 1, pathNode[1]))
            adjacent.append((pathNode[0] - 1, pathNode[1]))
            adjacent.append((pathNode[0], pathNode[1] + 1))
            adjacent.append((pathNode[0], pathNode[1] - 1))

            # Eliminate invalid adjacent connections and store valid ones
            options = []
            for x in range(len(adjacent)):
                if adjacent[x][0] in [self.width, -1] or \
                     adjacent[x][1] in [self.height, -1]:
                    # Out of grid bounds, eliminate option
                    pass
                elif len(self.graph[adjacent[x]]) > 0:
                    # Already connected to current or previous path, eliminate option
                    pass
                else:
                    options.append(adjacent[x])
            if options == []:
                print("DONE\nUnvisited:")
                for x in unvisited:
                    print(x)
                time.sleep(2)
                unvisitedRowsIdx = [i for i in range(len(unvisited)) \
                                    if len(unvisited[i]) > 0]
                print("unvisitedRowsIdx:", unvisitedRowsIdx)
                if len(unvisitedRowsIdx) == 0:
                    break
                randRowIdx = random.choice(unvisitedRowsIdx)
                print("randRowIdx:", randRowIdx)
                randColIdx = random.choice(unvisited[randRowIdx])
                print("randColIdx:", randColIdx)
                pathNode = (randColIdx, randRowIdx)
                unvisited[pathNode[1]] = [i for i in unvisited[pathNode[1]] \
                                          if i != pathNode[0]]
                print("NEW PATH:", pathNode)
                print("Inserted", pathNode, "Unvisited:")
                for x in unvisited:
                    print(x)
                time.sleep(2)
                pathLen = 1
                #break
            else:
                choice = random.choice(options)
                self.graph[pathNode].append(choice)
                self.graph[choice].append(pathNode)
                pathNode = choice
                unvisited[pathNode[1]] = [i for i in unvisited[pathNode[1]] \
                                          if i != pathNode[0]]
                print("Inserted", pathNode, "Unvisited:")
                for x in unvisited:
                    print(x)
                time.sleep(2)
                pathLen += 1
    def traverse(self):
        visited = []
        n = (0, 0)
        deadend = False
        while not deadend:
            print(n, "->", self.graph[n])
            visited.append(n)
            deadend = True
            for connection in self.graph[n]:
                if connection not in visited:
                    n = connection
                    deadend = False
                    break

myMaze = Maze(MAZE_WIDTH, MAZE_HEIGHT)
myMaze.setup()
print("\n\nMain\n\n")
myMaze.traverse()
