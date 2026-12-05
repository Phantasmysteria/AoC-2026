import sys
sys.path.append('..')
from aocutils import InputMode, SolveStage, DaySolution, DayRunner
from aocutils import modCycle

from math import floor, inf
from collections import OrderedDict

class Day05(DaySolution):
    def __init__(self, inputData):
        super().__init__(inputData)

        self.buttons = [x[1:-1] for x in self.inputData[0].split(" ")]

    def pressButton(self, num, button):
        ret = num

        if button == 'bksp':
            ret = ret[:-1]
            return ret if len(ret) else "0"

        if button == "oct":
            ret = str(oct(int(ret)))[2:]
            return ret

        if "->" in button:
            ret = ret.replace(button[0], button[-1])
            return ret
        
        if "/" in button:
            ret = str(floor(int(ret) / int(button[1:])))
            return ret

        if "*" in button:
            ret = str(floor(int(ret) * int(button[1:])))
            return ret

        ret = button if ret == "0" else ret + button
        return ret

    def solveBothParts(self):
        totalVisitedNums = OrderedDict()
        currentNums = OrderedDict({"0": 0})

        while len(currentNums):
            currentNum, depth = currentNums.popitem(last = False)

            if currentNum in totalVisitedNums:
                totalVisitedNums[currentNum] = min(totalVisitedNums.get(currentNum, inf), depth)
            else:
                totalVisitedNums[currentNum] = depth

            for button in self.buttons:
                newNum = self.pressButton(currentNum, button)

                if len(newNum) > 4:
                    continue
                
                if newNum in currentNums and currentNums[newNum] > depth + 1:
                    currentNums[newNum] = depth + 1
                
                if newNum not in currentNums and newNum not in totalVisitedNums:
                    currentNums[newNum] = depth + 1

        partOne = sum([int(k) for k, v in totalVisitedNums.items() if v <= 3])
        partTwo = sum([int(k) for k in totalVisitedNums.keys()])

        return partOne, partTwo


if __name__ == "__main__":
    dayRunner = DayRunner(
        day = 5,
        daySolution = Day05,
        inputMode = InputMode.LINES,
        solveStage = SolveStage.ALL, 
        groupSep = " "
    )
    dayRunner.solveDay()