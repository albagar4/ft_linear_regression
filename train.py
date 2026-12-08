import sys
import math
import linear_regression.formulas as formulas
import linear_regression.parsing as parsing
import linear_regression.tools as tools

def main(learningRate: float, iterations: int, file: str):
    try:
        mileageList, pricesList = parsing.readData(file)

        if tools.identicalValues(mileageList):
            raise ValueError(f"{file}: cannot fit a line, all km values are identical")
        
        kmMean, kmStdDev = formulas.computeMeanStd(mileageList)
        stdMileage = formulas.standardize(mileageList, kmMean, kmStdDev)
        priceMean, priceStdDev = formulas.computeMeanStd(pricesList)
        if priceStdDev == 0:
            return parsing.writeResults(pricesList[0], 0)
        stdPrices = formulas.standardize(pricesList, priceMean, priceStdDev)

        theta0, theta1, i = 0, 0, 0
        while i < iterations:
            estimatedPrices = []
            for mileage in stdMileage:
                estimatedPrices.append(formulas.estimatePrice(mileage, theta0, theta1)) 
            tmp0 = formulas.calculateTmp0(stdPrices, estimatedPrices, learningRate)
            tmp1 = formulas.calculateTmp1(stdPrices, estimatedPrices, stdMileage, learningRate)

            theta0, theta1 = formulas.newThetas(theta0, theta1, tmp0, tmp1)
            i = i + 1

        theta1 = formulas.revertTheta1(theta1, priceStdDev, kmStdDev)
        theta0 = formulas.revertTheta0(theta0, theta1, priceStdDev, priceMean, kmMean)
        parsing.writeResults(theta0, theta1)

    except OSError as error:
        print(f"Error: {error.filename}: {error.strerror}", file=sys.stderr)
        sys.exit(1)
    except ValueError as error:
        print(f"Error: {error}", file=sys.stderr)
        sys.exit(1)

if __name__ == '__main__':
    if (len(sys.argv) == 1):
        main(0.1, 1000, "data/data.csv")
    elif (len(sys.argv) == 4):
        if not tools.isFloat(sys.argv[1]) or not tools.isInt(sys.argv[2]):
            print(f"Error: learning rate must be a number and iterations an integer (got '{sys.argv[1]}', '{sys.argv[2]}')", file=sys.stderr)
            sys.exit(1)
        elif float(sys.argv[1]) <= 0 or float(sys.argv[2]) <= 0:
            print("Error: learning rate and iterations must be greater than 0", file=sys.stderr)
            sys.exit(1)
        elif not math.isfinite(float(sys.argv[1])):
            print(f"Error: learning rate must be a finite number (got '{sys.argv[1]}')", file=sys.stderr)
            sys.exit(1)
        elif float(sys.argv[1]) >= 2:
            print("Error: learning rate must be lower than 2, otherwise training diverges", file=sys.stderr)
            sys.exit(1)
        else:
            main(float(sys.argv[1]), int(sys.argv[2]), sys.argv[3])
    else:
        print("Usage:\n"
              "  python3 train.py (defaults: 0.1 1000 data/data.csv)\n"
              "  python3 train.py <learning_rate> <iterations> <data_file>", file=sys.stderr)