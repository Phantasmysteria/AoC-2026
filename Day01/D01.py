import sys
sys.path.append('..')
import aocutils
from aocutils import InputMode

from collections import Counter
from math import prod

givenData = aocutils.parseGivenData(day=1, inputMode=InputMode.LINES)

def solve(isExample: bool) -> tuple[int, int]:
    currInput = givenData["inputTest" if isExample else "inputSelf"]

    counter = Counter(list(map(int, currInput)))
    sortedByCount = [x[0] for x in counter.most_common()]

    partOne = prod(sortedByCount[0:3])
    partTwo = prod(sortedByCount[-3:])
    
    return partOne, partTwo


if __name__ == "__main__":
    aocutils.printSolution(day=1, givenData=givenData, testResult=solve(True), selfResult=solve(False), parts=2)