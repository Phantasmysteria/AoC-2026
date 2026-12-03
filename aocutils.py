from typing import List, Any
import itertools
import shutil
from pprint import pformat
from enum import Enum
from dataclasses import dataclass
from glob import glob

# So I finally decided to search up how to print until column end
TERMINAL_COLUMNS = shutil.get_terminal_size().columns
class InputMode(Enum):
    LINES = 0
    LINES_WITH_TRAILING_SPACES = 1
    LINES_SPLIT_CHARS = 2
    LINE_SPLIT_CHARS = 3
    GROUPS = 4

class SolveStage(Enum):
    PART_ONE_TEST = 0
    PART_ONE_SELF = 1
    PART_TWO_TEST = 2
    PART_TWO_SELF = 3
    ALL = 4

    def __str__(self) -> str:
        return str(self.name).title().replace("_", " ")

@dataclass
class CaseSet:
    inputData: Any
    partOneExpected: int | str = None
    partTwoExpected: int | str = None
    partOneActual: int | str = None
    partTwoActual: int | str = None

class DaySolution:
    def __init__(self, inputData: Any) -> None:
        self.inputData = inputData

    def prepBothParts(self) -> None:
        return

    def solvePartOne(self) -> int | str:
        return None

    def solvePartTwo(self) -> int | str:
        return None

    def solveBothParts(self) -> tuple[int | str, int | str]:
        return None, None

    def __repr__(self) -> str:
        return f"DaySolution()"

class DayRunner:
    def __init__(self, day: int, daySolution: type[DaySolution], inputMode: InputMode, solveStage: SolveStage, groupSep: str = " ") -> None:
        self.day: str = f"{day:02d}"
        self.daySolution: type[DaySolution] = daySolution
        self.inputMode: InputMode = inputMode
        self.solveStage: SolveStage = solveStage
        self.groupSep: str = groupSep

        self.caseSets: dict[str, CaseSet] = getCaseSets(self.day, inputMode, solveStage, groupSep)
        self.caseNames: tuple[str] = tuple(self.caseSets.keys())

    def solveDay(self) -> None:
        match self.solveStage:

            case SolveStage.PART_ONE_TEST | SolveStage.PART_ONE_SELF:
                for caseName in self.caseNames:
                    if (self.solveStage == SolveStage.PART_ONE_TEST) and (not caseName.startswith("Test")):
                        continue
                    
                    caseInputData = self.caseSets[caseName].inputData
                    
                    daySol = self.daySolution(inputData = caseInputData)
                    daySol.prepBothParts()

                    result = daySol.solveBothParts()[0]
                    if result is None:
                        result = daySol.solvePartOne()

                    self.caseSets[caseName].partOneActual = result

            case SolveStage.PART_TWO_TEST | SolveStage.PART_TWO_SELF:
                for caseName in self.caseNames:
                    if (self.solveStage == SolveStage.PART_TWO_TEST) and (not caseName.startswith("Test")):
                        continue
                    
                    caseInputData = self.caseSets[caseName].inputData
                    
                    daySol = self.daySolution(inputData = caseInputData)
                    daySol.prepBothParts()

                    result = daySol.solveBothParts()[1]
                    if result is None:
                        result = daySol.solvePartTwo()

                    self.caseSets[caseName].partTwoActual = result

            
            case SolveStage.ALL:
                for caseName in self.caseNames:
                    caseInputData = self.caseSets[caseName].inputData
                    
                    daySol = self.daySolution(inputData = caseInputData)
                    daySol.prepBothParts()

                    result = daySol.solveBothParts()
                    if result == (None, None):
                        result = (daySol.solvePartOne(), daySol.solvePartTwo())

                    self.caseSets[caseName].partOneActual = result[0]
                    self.caseSets[caseName].partTwoActual = result[1]

        self.printResults()

    def printResults(self) -> None:
        print()
        print("=" * TERMINAL_COLUMNS)
        print(f"DAY {self.day} - {str(self.solveStage)}")
        print("=" * TERMINAL_COLUMNS)
        print()
        match self.solveStage:
            
            case SolveStage.PART_ONE_TEST:
                for caseName in self.caseNames:
                    if not caseName.startswith("Test"):
                        continue

                    print(caseName)
                    print(f"Input: {self.caseSets[caseName].inputData}")
                    print()

                    if self.caseSets[caseName].partOneExpected is None:
                        print(f"Part 1 - Actual === {self.caseSets[caseName].partOneActual}")
                    else:
                        print(f"Part 1 - Expected / Actual === {self.caseSets[caseName].partOneExpected} / {self.caseSets[caseName].partOneActual} === {"PASS" if self.caseSets[caseName].partOneExpected == self.caseSets[caseName].partOneActual else "FAIL"}")
                    
                    print()
                    print("-" * TERMINAL_COLUMNS)
                    print()

            case SolveStage.PART_ONE_SELF:
                for caseName in self.caseNames:
                    print(caseName)
                    print(f"Input: {self.caseSets[caseName].inputData}")
                    print()

                    if self.caseSets[caseName].partOneExpected is None:
                        print(f"Part 1 - Actual === {self.caseSets[caseName].partOneActual}")
                    else:
                        print(f"Part 1 - Expected / Actual === {self.caseSets[caseName].partOneExpected} / {self.caseSets[caseName].partOneActual} === {"PASS" if self.caseSets[caseName].partOneExpected == self.caseSets[caseName].partOneActual else "FAIL"}")

                    print()
                    print("-" * TERMINAL_COLUMNS)
                    print()

            case SolveStage.PART_TWO_TEST:
                for caseName in self.caseNames:
                    if not caseName.startswith("Test"):
                        continue

                    print(caseName)
                    print(f"Input: {self.caseSets[caseName].inputData}")
                    print()

                    if self.caseSets[caseName].partTwoExpected is None:
                        print(f"Part 2 - Actual === {self.caseSets[caseName].partTwoActual}")
                    else:
                        print(f"Part 2 - Expected / Actual === {self.caseSets[caseName].partTwoExpected} / {self.caseSets[caseName].partTwoActual} === {"PASS" if self.caseSets[caseName].partTwoExpected == self.caseSets[caseName].partTwoActual else "FAIL"}")

                    print()
                    print("-" * TERMINAL_COLUMNS)
                    print()

            case SolveStage.PART_TWO_SELF:
                for caseName in self.caseNames:
                    print(caseName)
                    print(f"Input: {self.caseSets[caseName].inputData}")
                    print()

                    if self.caseSets[caseName].partTwoExpected is None:
                        print(f"Part 2 - Actual === {self.caseSets[caseName].partTwoActual}")
                    else:
                        print(f"Part 2 - Expected / Actual === {self.caseSets[caseName].partTwoExpected} / {self.caseSets[caseName].partTwoActual} === {"PASS" if self.caseSets[caseName].partTwoExpected == self.caseSets[caseName].partTwoActual else "FAIL"}")

                    print()
                    print("-" * TERMINAL_COLUMNS)
                    print()

            case SolveStage.ALL:
                for caseName in self.caseNames:
                    print(caseName)
                    print(f"Input: {self.caseSets[caseName].inputData}")
                    print()

                    if self.caseSets[caseName].partOneExpected is None:
                        print(f"Part 1 - Actual === {self.caseSets[caseName].partOneActual}")
                    else:
                        print(f"Part 1 - Expected / Actual === {self.caseSets[caseName].partOneExpected} / {self.caseSets[caseName].partOneActual} === {"PASS" if self.caseSets[caseName].partOneExpected == self.caseSets[caseName].partOneActual else "FAIL"}")

                    if self.caseSets[caseName].partTwoExpected is None:
                        print(f"Part 2 - Actual === {self.caseSets[caseName].partTwoActual}")
                    else:
                        print(f"Part 2 - Expected / Actual === {self.caseSets[caseName].partTwoExpected} / {self.caseSets[caseName].partTwoActual} === {"PASS" if self.caseSets[caseName].partTwoExpected == self.caseSets[caseName].partTwoActual else "FAIL"}")
                    
                    print()
                    print("-" * TERMINAL_COLUMNS)
                    print()

    def __repr__(self) -> str:
        return f"DayRunner(Day {self.day}, \nCases: {pformat(self.caseSets)})"


def getCaseSets(day: str, inputMode: InputMode, solveStage: SolveStage, groupSep: str = " ") -> dict[str, CaseSet]:
    caseSets: dict[str, CaseSet] = {}
    filePaths: List[str] = glob("*.txt")
    caseNames: List[str] = sorted(set([y[1] if len(y) == 3 else "-".join(y[1:3]) for y in [x[:-4].split("-") for x in filePaths]]))

    for caseName in caseNames:
        inputData: Any = parseInputFile(f"D{day}-{caseName}-Input.txt", inputMode, groupSep)
        outputData: tuple[int | str, int | str] = parseOutputFile(f"D{day}-{caseName}-Output.txt")
        caseSets[caseName] = CaseSet(
            inputData = inputData,
            partOneExpected = outputData[0],
            partTwoExpected = outputData[1]
        )

    return caseSets

def parseInputFile(filename: str, inputMode: InputMode, groupSep: str = " ") -> Any:
    with open(filename, "r") as f:
        match inputMode:
            case InputMode.LINES:
                return [item.rstrip() for item in f.readlines()]
            case InputMode.LINES_WITH_TRAILING_SPACES:
                return [item[:-1] if item[-1] == '\n' else item for item in f.readlines()]
            case InputMode.LINES_SPLIT_CHARS:
                return [[x for x in item.strip()] for item in f.readlines()]
            case InputMode.LINE_SPLIT_CHARS:
                return [x for x in f.readline()]
            case InputMode.GROUPS:
                return [list(group) for key, group in itertools.groupby([item.rstrip() for item in f.readlines()], lambda x: x == groupSep) if not key]

def parseOutputFile(filename: str) -> tuple[int | str, int | str]:
    ret: List[int | str] = [None, None]

    with open(filename, "r") as f:
        fileContent: List[str] = f.readlines()
        for i in range(2):
            if len(fileContent[i]) <= 4:
                continue
            partOutput: str = fileContent[i][4:].strip()
            if not partOutput:
                continue
            try:
                ret[i] = int(partOutput)
            except ValueError:
                ret[i] = partOutput

    return tuple(ret)


def modCycle(num: int, m: int, zeroToMax: bool = False) -> int:
    modNum: int = (num + m) % m
    if zeroToMax and modNum == 0:
        return m
    return modNum