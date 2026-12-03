import sys
sys.path.append('..')
from aocutils import InputMode, SolveStage, DaySolution, DayRunner
from aocutils import modCycle

from collections import Counter

class Day02(DaySolution):
    def __init__(self, inputData):
        super().__init__(inputData)

        self.colorMap = {
                'r': 0,
                'o': 1,
                'y': 2,
                'g': 3,
                'b': 4,
                'v': 5
            }
        
        self.robotProgram = [0, *[self.colorMap[x] for x in self.inputData]]

    def solvePartOne(self):
        partOne = 0
        for i in range(len(self.robotProgram) - 1):
            partOne += modCycle(self.robotProgram[i+1] - self.robotProgram[i], 6, True)
        return partOne

    def solvePartTwo(self):
        robotProgramCounter = Counter(self.robotProgram)
        robotDistinctColors = [0, *sorted(robotProgramCounter.keys(), reverse=True)[:-1]]
        robotColorCount = robotProgramCounter.values()
    
        partTwo = 0
        partTwo += 6 * (sum(robotColorCount) - len(robotColorCount))
        for i in range(len(robotDistinctColors) - 1):
            partTwo += modCycle(robotDistinctColors[i+1] - robotDistinctColors[i], 6, True)

        return partTwo

if __name__ == "__main__":
    dayRunner = DayRunner(
        day = 2,
        daySolution = Day02,
        inputMode = InputMode.LINE_SPLIT_CHARS,
        solveStage = SolveStage.ALL, 
        groupSep = " "
    )
    dayRunner.solveDay()