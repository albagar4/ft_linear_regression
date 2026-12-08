import math
import sys
import linear_regression.formulas as formulas
import linear_regression.tools as tools

def retrieveThetas() -> tuple[float, float]:
    try:
        with open("data/results.csv", "r", encoding="utf-8") as file:
            try:
                lines = file.read().splitlines()
                if len(lines) != 2 or lines[0] != "theta0,theta1":
                    raise ValueError("data/results.csv: invalid format, run train.py again")
                theta0, theta1 = lines[1].split(",")

                if not tools.isFloat(theta0) or not tools.isFloat(theta1):
                    raise ValueError("data/results.csv: thetas must be numbers, run train.py again")
                if not math.isfinite(float(theta0)) or not math.isfinite(float(theta1)):
                    raise ValueError("data/results.csv: thetas must be finite numbers, run train.py again")
            
            except ValueError as error:
                raise ValueError(error) from None
    except FileNotFoundError:
        return 0.0, 0.0

    return float(theta0), float(theta1)

def main():
    try:
        theta0, theta1 = retrieveThetas()
        mileage = input("Enter the car's mileage (km): ").strip()
        if not tools.isFloat(mileage):
            print(f"Error: mileage must be a number", file=sys.stderr)
            sys.exit(1)
        elif float(mileage) < 0 or not math.isfinite(float(mileage)):
            print(f"Error: mileage must be a finite number, 0 or greater", file=sys.stderr)
            sys.exit(1)
        else:
            price = formulas.estimatePrice(float(mileage), theta0, theta1)
            if (price >= 0):
                print(f"Estimated price for {mileage}km: {price:.2f}€")
            else:
                print(f"Can't estimate a price for {mileage}km: it's too far from the training data")
    except OSError as error:
        print(f"Error: {error.filename}: {error.strerror}", file=sys.stderr)
        sys.exit(1)
    except (ValueError) as error:
        print(f"Error: {error}", file=sys.stderr)
        sys.exit(1)
    except (EOFError, KeyboardInterrupt):
        print("\nError: no mileage entered", file=sys.stderr)
        sys.exit(1)
    

if __name__ == '__main__':
    main() 
