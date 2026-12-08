import sys
import linear_regression.parsing as parsing
import linear_regression.formulas as formulas

def main():
    try:
        mileageList, pricesList = parsing.readData("data/data.csv")
        theta0, theta1 = parsing.retrieveThetas()
        if theta0 == 0 and theta1 == 0:
            print("Warning: the model is not trained yet, run train.py first", file=sys.stderr)

        estimatedPrices = []
        for mileage in mileageList:
            estimatedPrices.append(formulas.estimatePrice(mileage, theta0, theta1))
        priceMean, priceStdDev = formulas.computeMeanStd(pricesList)

        if priceStdDev == 0:
            print("R²: not defined (all prices are identical)")
        else:
            r2Score = formulas.calculateR2Score(pricesList, estimatedPrices, priceMean)
            print(f"R²: {r2Score:.2f} (the model explains {(r2Score*100):.2f}% of the price variation)")

        mae = formulas.calculateMAE(pricesList, estimatedPrices)
        print(f"MAE: {mae:.2f}€ (average error per car)")

    except OSError as error:
        print(f"Error: {error.filename}: {error.strerror}", file=sys.stderr)
        sys.exit(1)
    except ValueError as error:
        print(f"Error: {error}", file=sys.stderr)
        sys.exit(1)

if __name__ == '__main__':
    main()