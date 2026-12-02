import sys
sys.path.append('..')
import aocutils
from aocutils import InputMode

from collections import Counter

givenData = aocutils.parseGivenData(day=2, inputMode=InputMode.LINE_SPLIT_CHARS)

def solve(isExample: bool) -> tuple[int, int]:
    currInput = givenData["inputTest" if isExample else "inputSelf"]

    colorMap = {
        'r': 0,
        'o': 1,
        'y': 2,
        'g': 3,
        'b': 4,
        'v': 5
    }

    robotProgram = [0, *[colorMap[x] for x in currInput]]

    # Part 1 Solution

    partOne = 0
    for i in range(len(robotProgram) - 1):
        localDist = aocutils.modCycle(robotProgram[i+1] - robotProgram[i], 6, True)
        partOne += localDist

    # Part 2 Solution
    
    robotProgramCounter = Counter(robotProgram)
    robotDistinctColors = [0, *sorted(robotProgramCounter.keys(), reverse=True)[:-1]]
    robotColorCount = robotProgramCounter.values()

    partTwo = 0
    partTwo += 6 * (sum(robotColorCount) - len(robotColorCount))
    for i in range(len(robotDistinctColors) - 1):
        localDist = aocutils.modCycle(robotDistinctColors[i+1] - robotDistinctColors[i], 6, True)
        partTwo += localDist

    return partOne, partTwo


if __name__ == "__main__":
    aocutils.printSolution(day=2, givenData=givenData, testResult=solve(True), selfResult=solve(False), parts=2)