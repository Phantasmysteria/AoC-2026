import sys
sys.path.append('..')
from aocutils import InputMode, SolveStage, DaySolution, DayRunner, Grid2D
from aocutils import modCycle

from pprint import pformat
from math import sqrt
from pathlib import Path

import numpy as np

np.set_printoptions(threshold=np.inf, linewidth=np.inf)

class Day06(DaySolution):
    def __init__(self, inputData, caseName):
        super().__init__(inputData, caseName)

        self.parsed = [x.split("-") for x in inputData]
        self.parsed = [(int(x[0]), [int(y) for y in x[1].split(",")]) for x in self.parsed]

        self.adjList = {}

        for m, ns in self.parsed:
            for n in ns:
                if m not in self.adjList:
                    self.adjList[m] = []
                self.adjList[m].append(n)

                if n not in self.adjList:
                    self.adjList[n] = []
                self.adjList[n].append(m)

        
        self.adjListItems = sorted(self.adjList.items(), key=lambda x: len(x[1]))
        self.adjList = dict(self.adjListItems)

        self.vertices = list(self.adjList.keys())
        self.sideLength = int(sqrt(len(self.vertices)))

        self.graphGrid = Grid2D(
            height = self.sideLength,
            width = self.sideLength
        )

    def prepBothParts(self):
        # Process the adjacency list into an actual 2D grid, because...

        # Place from one corner to the opposite corner, with a set orientation
        corner, cornerAdj1, cornerAdj2 = self.adjListItems[0][0], self.adjListItems[0][1][0], self.adjListItems[0][1][1]

        placed = set((corner, cornerAdj1, cornerAdj2))

        self.graphGrid[0,0] = corner
        self.graphGrid[0,1] = cornerAdj1
        self.graphGrid[1,0] = cornerAdj2

        # Place from top now
        for i in range(1, self.graphGrid.height):
            currElement = self.graphGrid[0, i]

            if i != self.graphGrid.height - 1:
                rightElement, downElement = sorted([x for x in self.adjList[currElement] if x != self.graphGrid[0, i-1]], key = lambda x: len(self.adjList[x]))
                self.graphGrid[0, i+1] = rightElement
                self.graphGrid[1, i] = downElement
                placed.add(rightElement)
                placed.add(downElement)
            else:
                downElement = [x for x in self.adjList[currElement] if x != self.graphGrid[0, i-1]][0]
                self.graphGrid[1, i] = downElement
                placed.add(downElement)


        # Place from left col
        for i in range(1, self.graphGrid.width):
            currElement = self.graphGrid[i, 0]

            if i != self.graphGrid.width - 1:
                downElement, rightElement = sorted([x for x in self.adjList[currElement] if x != self.graphGrid[i-1, 0]], key = lambda x: len(self.adjList[x]))
                self.graphGrid[i+1, 0] = downElement
                self.graphGrid[i, 1] = rightElement
                placed.add(downElement)
                placed.add(rightElement)
            else:
                rightElement = [x for x in self.adjList[currElement] if x != self.graphGrid[i-1, 0]][0]
                self.graphGrid[i, 1] = rightElement
                placed.add(rightElement)

        # Place inner elements
        for r in range(1, self.graphGrid.height - 1):
            for c in range(1, self.graphGrid.width):
                currElement = self.graphGrid[r, c]

                missingElement = [x for x in self.adjList[currElement] if x not in placed]

                if not len(missingElement):
                    continue

                missingElement = missingElement[0]

                self.graphGrid[r+1, c] = missingElement
                placed.add(missingElement)

        self.graphGrid.createGridOrientations()


    def solvePartOne(self):
        # ...it basically trivializes part 1... ^v^

        partOne = self.graphGrid.getMidpoint()

        return partOne

    def solvePartTwo(self):
        # ...and part 2! ^v^

        # Decipher the orientation from the given information
        # Actual: ID 1: (47, 30) | ID 2: (29, 59) | ID 3: (56, 35)
        # row: 2 <= 1 <= 3
        # col: 1 <= 3 <= 2
        #
        # Test: ID 1: (11, 20) | ID 2: (10, 22) | ID 3: (12, 20)
        # row: 2 <= 1 <= 3
        # col: 1 <= 3 <= 2 
        # 
        # They have the same order

        testCoords = np.array([
            [11, 20],
            [10, 22],
            [12, 20]
        ])

        selfCoords = np.array([
            [47, 30],
            [29, 59],
            [56, 35]
        ])

        checkCoords = testCoords if "Test" in self.caseName else selfCoords
        checkID = 7 if "Test" in self.caseName else 2026

        firstIDCoords = None

        for gridView in self.graphGrid.orientations:
            firstIDCoords = np.array([
                np.argwhere(gridView == 1)[0],
                np.argwhere(gridView == 2)[0],
                np.argwhere(gridView == 3)[0]
            ])

            # Check whether they satisfy above conditions
            if (firstIDCoords[1,0] <= firstIDCoords[0,0] <= firstIDCoords[2,0]) and (firstIDCoords[0,1] <= firstIDCoords[2,1] <= firstIDCoords[1,1]):
                break

        # All three should be the same, so we take the first coordinates
        coordOffset = (checkCoords - firstIDCoords)[0]

        targetIDCoords = np.argwhere(gridView == checkID)[0]
        transformedIDCoords = targetIDCoords + coordOffset

        partTwo = f"{transformedIDCoords[0]},{transformedIDCoords[1]}"

        return partTwo


if __name__ == "__main__":
    dayRunner = DayRunner(
        day = 6,
        daySolution = Day06,
        inputMode = InputMode.LINES,
        solveStage = SolveStage.ALL,
        groupSep = " "
    )
    dayRunner.solveDay(printInputs = False)