from typing import List, Any
import itertools
import pprint
from enum import Enum

class InputMode(Enum):
    LINES = 0
    LINES_WITH_TRAILING_SPACES = 1
    GROUPS = 2

# I noticed inputs are rarely different per part in the same day
def getInputFilename(day: str, part: int = -1) -> str:
    match part:
        case 0:
            return f"inputD{day}Ex.txt"
        case 1:
            return f"inputD{day}P1.txt"
        case 2:
            return f"inputD{day}P2.txt"
        case _:
            return f"inputD{day}.txt"

# Forgot to take into account the different example outputs for each part last year
def parseExampleOutput(day: str, part: int = 1) -> int | str:
    out = None
    with open(f"outputD{day}P{part}Ex.txt", "r") as f:
        out = f.readline().rstrip()
    try:
        return int(out)
    except ValueError:
        return out

# Consolidate last year's input parsing methods
def parseInput(day: str, part: int = -1, inputMode: InputMode = InputMode.LINES, groupSep: str = " ") -> List[str]:
    with open(getInputFilename(day, part), "r") as f:
        match inputMode:
            case InputMode.LINES:
                return [item.rstrip() for item in f.readlines()]
            case InputMode.LINES_WITH_TRAILING_SPACES:
                return [item[:-1] if item[-1] == '\n' else item for item in f.readlines()]
            case InputMode.GROUPS:
                return [list(group) for key, group in itertools.groupby([item.rstrip() for item in f.readlines()], lambda x: x == groupSep) if not key]

# Output pretty print
def outputToTextFile(data: Any) -> None:
    with open("outputPrint.txt", "w") as f:
        f.write(pprint.pformat(data))