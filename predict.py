import math
import sys
import linear_regression.formulas as formulas
import linear_regression.tools as tools
import linear_regression.parsing as parsing

def main():
    try:
        theta0, theta1 = parsing.retrieveThetas()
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
