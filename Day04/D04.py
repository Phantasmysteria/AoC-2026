import sys
sys.path.append('..')
from aocutils import InputMode, SolveStage, DaySolution, DayRunner
from aocutils import modCycle

from collections import Counter
import itertools

class Day04(DaySolution):
    def __init__(self, inputData):
        super().__init__(inputData)

    def getBarcodeInstruction(self, barcode, counts, length):

        uniqueColors = counts.keys()

        # Get the trivial cases out first
        if len(uniqueColors) == 1 or (len(uniqueColors) == 2 and ("?" in uniqueColors)):
            return 1

        # General logic, iterate through possible slices
        for sliceLength in range(1, length + 1):
            potentialCode = ["?" for _ in range(sliceLength)]
            fit = True
            batches = list(itertools.batched(barcode, sliceLength))

            for batch in batches:
                # Try inserting into potential code
                for i in range(len(batch)):
                    if potentialCode[i] == "?":
                        potentialCode[i] = batch[i]
                        continue
                    if potentialCode[i] != batch[i] and batch[i] != "?":
                        fit = False
                        break

            if fit:
                break

        return sliceLength

    def solveBothParts(self):

        partOneBarcodeInfo = [(x, Counter(x), len(x)) for x in self.inputData]
        partOne = sum([self.getBarcodeInstruction(barcode, counts, length) for barcode, counts, length in partOneBarcodeInfo])

        partTwoFullBarcode = list(itertools.chain.from_iterable(self.inputData))
        partTwo = self.getBarcodeInstruction(partTwoFullBarcode, Counter(partTwoFullBarcode), len(partTwoFullBarcode))

        return partOne, partTwo

if __name__ == "__main__":
    dayRunner = DayRunner(
        day = 4,
        daySolution = Day04,
        inputMode = InputMode.LINES_SPLIT_CHARS,
        solveStage = SolveStage.ALL, 
        groupSep = " "
    )
    dayRunner.solveDay()