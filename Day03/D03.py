import sys
sys.path.append('..')
from aocutils import InputMode, SolveStage, DaySolution, DayRunner

import numpy as np

class Day03(DaySolution):
    def __init__(self, inputData):
        super().__init__(inputData)

        self.inputGrid = np.array(self.inputData)

        self.gridHeight, self.gridWidth = self.inputGrid.shape
        self.treePositions = np.argwhere(self.inputGrid == '#')


    def checkSquare(self, x, y, length):
        corners = (np.array([x + length, y]), np.array([x, y + length]), np.array([x + length, y + length]))

        for corner in corners:
            cornerExistsInGrid = np.any(np.all(self.treePositions == corner, axis = 1))

            if not cornerExistsInGrid:
                return False

        return True

    # There has to be a better way to do this than whatever this is XD
    def checkRotatedSquares(self, x, y, length):
        ret = 0
        
        topRightRotationOffsets = np.array(list(enumerate([i for i in range(length, 0, -1)])))
        bottomLeftRotationOffsets = topRightRotationOffsets - length
        bottomLeftRotationOffsets[:, 0] = np.abs(bottomLeftRotationOffsets[:, 0])
        bottomRightRotationOffsets = np.array([[length, length - i * 2] for i in range(length)])

        cornerOffsets = np.transpose(np.stack([topRightRotationOffsets, bottomLeftRotationOffsets, bottomRightRotationOffsets]), (1, 0, 2))

        corners = cornerOffsets + np.array([x, y])

        for cornerSet in corners:
            allCornersExist = True
            for corner in cornerSet:
                cornerExistsInGrid = np.any(np.all(self.treePositions == corner, axis = 1))
                if not cornerExistsInGrid:
                    allCornersExist = False
                    break

            if allCornersExist:
                ret += 1

        return ret

    def solvePartOne(self):
        partOne = 0

        for treePos in self.treePositions:
            treeX, treeY = treePos

            maxCheckSideLength = min(self.gridHeight - treeX, self.gridWidth - treeY)
            if maxCheckSideLength == 0:
                continue

            for i in range(1, maxCheckSideLength):
                if self.checkSquare(treeX, treeY, i):
                    partOne += 1

        return partOne

    def solvePartTwo(self):
        partTwo = 0

        for treePos in self.treePositions:
            treeX, treeY = treePos

            maxCheckSideLength = max(self.gridHeight - treeX, self.gridWidth - treeY)
            if maxCheckSideLength == 0:
                continue

            for i in range(1, maxCheckSideLength):
                partTwo += self.checkRotatedSquares(treeX, treeY, i)

        return partTwo


if __name__ == "__main__":
    dayRunner = DayRunner(
        day = 3,
        daySolution = Day03,
        inputMode = InputMode.LINES_SPLIT_CHARS,
        solveStage = SolveStage.ALL, 
        groupSep = " "
    )
    dayRunner.solveDay()