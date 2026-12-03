import sys
sys.path.append('..')
from aocutils import InputMode, SolveStage, DaySolution, DayRunner

from collections import Counter
from math import prod

class Day01(DaySolution):
    def __init__(self, inputData):
        super().__init__(inputData)

    def solveBothParts(self):
        itemCounter = Counter(list(map(int, self.inputData)))
        itemsSortedByCount = [x[0] for x in itemCounter.most_common()]

        partOne = prod(itemsSortedByCount[0:3])
        partTwo = prod(itemsSortedByCount[-3:])

        return partOne, partTwo

if __name__ == "__main__":
    dayRunner = DayRunner(
        day = 1,
        daySolution = Day01,
        inputMode = InputMode.LINES,
        solveStage = SolveStage.ALL, 
        groupSep = " "
    )
    dayRunner.solveDay()