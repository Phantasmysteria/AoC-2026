import sys
sys.path.append('..')
from aocutils import InputMode, SolveStage, DaySolution, DayRunner

from z3 import Real, Solver, sat
import re
from collections import defaultdict

class Day07(DaySolution):
    def __init__(self, inputData, caseName):
        super().__init__(inputData, caseName)

        # The day I finally decided to learn z3

        self.parsedInstructions = defaultdict(list)
        self.solverX = Solver()
        self.solverY = Solver()
        self.varNames = set()
        self.vars = None

    def prepBothParts(self):
        matchPattern = re.compile(
            r"(?P<place>((\w+) is at (\d+),(\d+)))|(?P<from>((\w+) is ([+-]\d+),([+-]\d+)) from (\w+))|(?P<between>((\w+) is between (\w+) and (\w+)))"
        )

        for instr in self.inputData:
            match = matchPattern.match(instr)
            if match:
                eqnType = match.lastgroup

                match eqnType:
                    case "place":
                        self.parsedInstructions[eqnType].append(
                            (match.group(3), int(match.group(4)), int(match.group(5)))
                        )
                        self.varNames.add(match.group(3))
                    case "from":
                        self.parsedInstructions[eqnType].append(
                            (match.group(8), match.group(11), int(match.group(9)), int(match.group(10)))
                        )
                        self.varNames.update((match.group(8), match.group(11)))

                    case "between":
                        self.parsedInstructions[eqnType].append(
                            (match.group(14), match.group(15), match.group(16))
                        )
                        self.varNames.update((match.group(14), match.group(15), match.group(16)))

        self.vars = {x: Real(x) for x in self.varNames}

        for eqn in self.parsedInstructions["place"]:
            self.solverX.add(self.vars[eqn[0]] == eqn[1])
            self.solverY.add(self.vars[eqn[0]] == eqn[2])

        for eqn in self.parsedInstructions["from"]:
            self.solverX.add(self.vars[eqn[0]] == self.vars[eqn[1]] + eqn[2])
            self.solverY.add(self.vars[eqn[0]] == self.vars[eqn[1]] + eqn[3])

        for eqn in self.parsedInstructions["between"]:
            self.solverX.add(self.vars[eqn[0]] == (self.vars[eqn[1]] + self.vars[eqn[2]]) / 2)
            self.solverY.add(self.vars[eqn[0]] == (self.vars[eqn[1]] + self.vars[eqn[2]]) / 2)

    def solveBothParts(self):
        modelX = None
        modelY = None

        if self.solverX.check() == sat:
            modelX = self.solverX.model()

        if self.solverY.check() == sat:
            modelY = self.solverY.model()

        partOne = f"{modelX[self.vars["SHOVEL"]]},{modelY[self.vars["SHOVEL"]]}"
        partTwo = f"{modelX[self.vars["X"]]},{modelY[self.vars["X"]]}"

        return partOne, partTwo


if __name__ == "__main__":
    dayRunner = DayRunner(
        day = 7,
        daySolution = Day07,
        inputMode = InputMode.LINES,
        solveStage = SolveStage.ALL, 
        groupSep = " "
    )
    dayRunner.solveDay()