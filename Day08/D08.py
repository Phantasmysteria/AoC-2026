import sys
sys.path.append('..')
from aocutils import InputMode, SolveStage, DaySolution, DayRunner

from math import sqrt, floor

class Day08(DaySolution):
    def __init__(self, inputData, caseName):
        super().__init__(inputData, caseName)

        self.seed = [x for x in self.inputData[0][6:]]
        self.seedLength = len(self.seed)
        self.passwordStart = int(self.inputData[1][16:]) - 1
        self.passwordLength = int(self.inputData[2][17:])

    def getSeedIndexAtLetterIndex(self, index):
        # This took me way too long to visualize, I had to draw on my tablet a small slice of the beginning to get the math right... ^v^
        correspondingIndex = index

        while correspondingIndex >= self.seedLength:
            offsetIndex = correspondingIndex - self.seedLength
            currentTriangleGroupNum = floor((sqrt(8 * offsetIndex + 1) - 1) / 2)
            currentTriangleGroupOffset = int(offsetIndex - (currentTriangleGroupNum * (currentTriangleGroupNum + 1)) / 2)
            correspondingIndex = (currentTriangleGroupNum + 1) * 2 - currentTriangleGroupOffset - 2

        return correspondingIndex

    def solveBothParts(self):

        partOne = "".join([self.seed[self.getSeedIndexAtLetterIndex(i)] for i in range(self.passwordStart, self.passwordStart + self.passwordLength)])
        partTwo = "".join([self.seed[self.getSeedIndexAtLetterIndex(i)] for i in range(100000000000000 + self.passwordStart, 100000000000000 + self.passwordStart + self.passwordLength)])

        return partOne, partTwo


if __name__ == "__main__":
    dayRunner = DayRunner(
        day = 8,
        daySolution = Day08,
        inputMode = InputMode.LINES,
        solveStage = SolveStage.ALL, 
        groupSep = " "
    )
    dayRunner.solveDay()