import itertools
import shutil
import numpy as np
import numpy.typing as npt

from typing import List, Any
from pprint import pformat
from enum import Enum
from dataclasses import dataclass
from glob import glob
from math import floor, ceil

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
    def __init__(self, inputData: Any, caseName: str) -> None:
        self.inputData = inputData
        self.caseName = caseName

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

    def solveDay(self, printInputs = True) -> None:
        match self.solveStage:

            case SolveStage.PART_ONE_TEST | SolveStage.PART_ONE_SELF:
                for caseName in self.caseNames:
                    if (self.solveStage == SolveStage.PART_ONE_TEST) and (not caseName.startswith("Test")):
                        continue
                    
                    caseInputData = self.caseSets[caseName].inputData
                    
                    daySol = self.daySolution(inputData = caseInputData, caseName = caseName)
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
                    
                    daySol = self.daySolution(inputData = caseInputData, caseName = caseName)
                    daySol.prepBothParts()

                    result = daySol.solveBothParts()[1]
                    if result is None:
                        result = daySol.solvePartTwo()

                    self.caseSets[caseName].partTwoActual = result

            
            case SolveStage.ALL:
                for caseName in self.caseNames:
                    caseInputData = self.caseSets[caseName].inputData
                    
                    daySol = self.daySolution(inputData = caseInputData, caseName = caseName)
                    daySol.prepBothParts()

                    result = daySol.solveBothParts()
                    if result == (None, None):
                        result = (daySol.solvePartOne(), daySol.solvePartTwo())

                    self.caseSets[caseName].partOneActual = result[0]
                    self.caseSets[caseName].partTwoActual = result[1]

        self.printResults(printInputs)

    def printResults(self, printInputs = True) -> None:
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
                    if printInputs:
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
                    if printInputs:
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
                    if printInputs:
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
                    if printInputs:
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
                    if printInputs:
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

class Grid2D:
    def __init__(self, isString: bool = False, content: np.ndarray[tuple[int, int]] = None, height: int = 1, width: int = 1) -> None:
        self.height = height
        self.width = width
        self.grid: np.ndarray[tuple[int, int]] = np.zeros((height, width), dtype=(str if isString else int))
        self.isString = isString

        self.orientations = None

        if content is not None:
            self.grid = content
            self.height, self.width = content.shape

    def createGridOrientations(self) -> None:
        self.orientations = (
            self.grid,
            np.rot90(self.grid, k=1),
            np.rot90(self.grid, k=2),
            np.rot90(self.grid, k=3),
            np.flip(self.grid, axis=1),
            np.rot90(np.flip(self.grid, axis=1), k=1),
            np.rot90(np.flip(self.grid, axis=1), k=2),
            np.rot90(np.flip(self.grid, axis=1), k=3)
        )

    def getOffsetNeighbours(self, row: int, col: int, adjCoords: tuple[tuple[int, int]], wrap = False, indices = False) -> List[Any]:
        neighbourCoords = [(r, c) for r, c, b in [self.offset(row, col, x, y, wrap = wrap) for x, y in adjCoords] if b]

        if indices:
            return neighbourCoords

        ret = [self.grid[x,y] for x, y in neighbourCoords]

        return list(map(int, ret)) if not self.isString else ret

    def getMidpoint(self, floorRow = True, floorCol = True, index = False) -> tuple[int, int] | Any:
        midpointRow = (self.height - 1) / 2
        midpointCol = (self.width - 1) / 2

        midpointRow = floor(midpointRow) if floorRow else ceil(midpointRow)
        midpointCol = floor(midpointCol) if floorCol else ceil(midpointCol)
        
        if index:
            return (midpointRow, midpointCol)
        return self.grid[midpointRow, midpointCol]

    # Clockwise (up, right, down, left)
    def getFourNeighbours(self, row: int, col: int, wrap = False, indices = False) -> List[Any]:
        return self.getOffsetNeighbours(
            row = row,
            col = col,
            adjCoords = ((-1, 0), (0, 1), (1, 0), (0, -1)),
            wrap = wrap,
            indices = indices
        )

    # Clockwise (N, NE, E, SE, S, SW, W, NW)
    def getEightNeighbours(self, row: int, col: int, wrap = False, indices = False) -> List[Any]:
        return self.getOffsetNeighbours(
            row = row,
            col = col,
            adjCoords = ((-1, 0), (-1, 1), (0, 1), (1, 1), (1, 0), (1, -1), (0, -1), (-1, -1)),
            wrap = wrap,
            indices = indices
        )

    def offset(self, row1: int, col1: int, row2: int, col2: int, wrap = False) -> tuple[int, int, bool]:
        targetRow = row1 + row2
        targetCol = col1 + col2
        if not wrap:
            return (targetRow, targetCol, self.checkBounds(targetRow, targetCol))
        return (targetRow % self.height, targetCol % self.width, True)


    def checkBounds(self, row: int, col: int) -> bool:
        return (0 <= row < self.height) and (0 <= col < self.width)

    def __getitem__(self, key: Any) -> Any:
        return self.grid[key]

    def __setitem__(self, key: Any, value: Any) -> None:
        self.grid[key] = value

    def __repr__(self) -> str:
        return str(self.grid)
    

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