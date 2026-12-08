import sys
import matplotlib.pyplot as plt
import linear_regression.parsing as parsing
import linear_regression.formulas as formulas

BACKGROUND = "#fff5f8"
POINTS = "#f8bbd0"
POINTS_BORDER = "#e68aa9"
LINE = "#d81b60"
TEXT = "#6d3b4f"
GRID = "#f6d5e0"


def drawData(mileageList: list[float], pricesList: list[float]):
    plt.scatter(mileageList, pricesList, color=POINTS, edgecolors=POINTS_BORDER, label=f"Cars in the dataset ({len(mileageList)})")


def drawRegressionLine(mileageList: list[float], theta0: float, theta1: float):
    lowestMileage = 0
    highestMileage = max(mileageList)
    lowestPrice = formulas.estimatePrice(lowestMileage, theta0, theta1)
    highestPrice = formulas.estimatePrice(highestMileage, theta0, theta1)

    plt.plot([lowestMileage, highestMileage], [lowestPrice, highestPrice], color=LINE, label=f"Model: price = {(theta1):.4f} · km + {theta0:.0f}")


def decorateChart():
    figure = plt.gcf()
    axes = plt.gca()
    figure.set_facecolor(BACKGROUND)
    axes.set_facecolor(BACKGROUND)
    axes.tick_params(colors=TEXT)

    plt.title("How much is a car worth by its mileage?", fontsize=15, fontweight="bold", color=TEXT, pad=15)
    plt.xlabel("Mileage (km)", color=TEXT)
    plt.ylabel("Price (€)", color=TEXT)

    plt.grid(color=GRID)
    axes.spines["top"].set_visible(False)
    axes.spines["right"].set_visible(False)
    axes.spines["left"].set_color(POINTS_BORDER)
    axes.spines["bottom"].set_color(POINTS_BORDER)


def main():
    try:
        mileageList, pricesList = parsing.readData("data/data.csv")
        theta0, theta1 = parsing.retrieveThetas()

        drawData(mileageList, pricesList)
        if theta0 == 0 and theta1 == 0:
            print("Warning: the model is not trained yet, run train.py to see the line", file=sys.stderr)
        else:
            drawRegressionLine(mileageList, theta0, theta1)
        decorateChart()
        plt.show()

    except OSError as error:
        print(f"Error: {error.filename}: {error.strerror}", file=sys.stderr)
        sys.exit(1)
    except ValueError as error:
        print(f"Error: {error}", file=sys.stderr)
        sys.exit(1)
    except KeyboardInterrupt:
        print("\nPlot closed", file=sys.stderr)
        sys.exit(1)


if __name__ == '__main__':
    main()
