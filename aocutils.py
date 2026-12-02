from typing import List, Any
import itertools
import pprint
from enum import Enum

class InputMode(Enum):
    LINES = 0
    LINES_WITH_TRAILING_SPACES = 1
    LINES_SPLIT_CHARS = 2
    LINE_SPLIT_CHARS = 3
    GROUPS = 4

# I noticed inputs are rarely different per part in the same day
def getInputFilename(day: int, part: int = -1) -> str:
    dayString = f"{"0" if day < 10 else ""}{day}"
    match part:
        case 0:
            return f"inputD{dayString}Ex.txt"
        case 1:
            return f"inputD{dayString}P1.txt"
        case 2:
            return f"inputD{dayString}P2.txt"
        case _:
            return f"inputD{dayString}.txt"

# Forgot to take into account the different example outputs for each part last year
def parseExampleOutput(day: int, part: int = 1) -> int | str:
    out = None
    with open(f"outputD{"0" if day < 10 else ""}{day}P{part}Ex.txt", "r") as f:
        out = f.readline().rstrip()
    try:
        return int(out)
    except ValueError:
        return out

# Consolidate last year's input parsing methods
def parseInput(day: int, part: int = -1, inputMode: InputMode = InputMode.LINES, groupSep: str = " ") -> List[str]:
    with open(getInputFilename(day, part), "r") as f:
        match inputMode:
            case InputMode.LINES:
                return [item.rstrip() for item in f.readlines()]
            case InputMode.LINES_WITH_TRAILING_SPACES:
                return [item[:-1] if item[-1] == '\n' else item for item in f.readlines()]
            case InputMode.LINES_SPLIT_CHARS:
                return [[x for x in item] for item in f.readlines()]
            case InputMode.LINE_SPLIT_CHARS:
                return [x for x in f.readline()]
            case InputMode.GROUPS:
                return [list(group) for key, group in itertools.groupby([item.rstrip() for item in f.readlines()], lambda x: x == groupSep) if not key]

# Output pretty print
def outputToTextFile(data: Any) -> None:
    with open("outputPrint.txt", "w") as f:
        f.write(pprint.pformat(data))

def parseGivenData(day: int, inputMode: InputMode = InputMode.LINES, groupSep: str = " "):
    return {
        "inputTest": parseInput(day, 0, inputMode, groupSep),
        "inputSelf": parseInput(day, -1, inputMode, groupSep),
        "outputTestPart1": parseExampleOutput(day, 1),
        "outputTestPart2": parseExampleOutput(day, 2),
    }

def printTestSolve(givenData: dict[str, Any], result: tuple[Any, Any], parts: int = 2) -> None:
    print(f"Part 1 (TEST) | Expected: {givenData["outputTestPart1"]} | Actual: {result[0]} | {"PASS" if givenData["outputTestPart1"] == result[0] else "FAIL"}")
    if parts == 2:
        print(f"Part 2 (TEST) | Expected: {givenData["outputTestPart2"]} | Actual: {result[1]} | {"PASS" if givenData["outputTestPart2"] == result[1] else "FAIL"}")

def printSelfSolve(result: tuple[Any, Any], parts: int = 2) -> None:
    print(f"Part 1 | Output: {result[0]}")
    if parts == 2:
        print(f"Part 2 | Output: {result[1]}")

def printSolution(day: int, givenData: dict[str, Any], testResult: tuple[Any, Any] = (0, 0), selfResult: tuple[Any, Any] = (0, 0), parts: int = 2) -> None:
    print()
    print("==============================================================================================")
    print(f"DAY {"0" if day < 10 else ""}{day}")
    print("==============================================================================================")
    print()
    printTestSolve(givenData, testResult, parts)
    print()
    print("----------------------------------------------------------------------------------------------")
    print()
    printSelfSolve(selfResult, parts)
    print()
    print("----------------------------------------------------------------------------------------------")
    print()

def modCycle(num: int, m: int, zeroToMax: bool = False) -> int:
    modNum = (num + m) % m
    if zeroToMax and modNum == 0:
        return m
    return modNum