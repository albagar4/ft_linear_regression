import sys
import formulas
import parsing

def is_float(element: str) -> bool:
    if element is None: 
        return False
    try:
        float(element)
        return True
    except ValueError:
        return False

def is_int(element: str) -> bool:
    if element is None: 
        return False
    try:
        int(element)
        return True
    except ValueError:
        return False

def main(learning_rate: float, iterations: int, file: str) -> tuple[float, float]:
    try:
        mileages, prices = parsing.read_data(file)

        km_mean, km_std_dev = formulas.compute_mean_std(mileages)
        std_mileage = formulas.standardize(mileages, km_mean, km_std_dev)
        price_mean, price_std_dev = formulas.compute_mean_std(prices)
        std_prices = formulas.standardize(prices, price_mean, price_std_dev)

        theta0, theta1, i = 0, 0, 0
        while i < iterations:
            estimated_prices = formulas.estimate_price(std_mileage, theta0, theta1)
            tmp0 = formulas.calculate_tmp0(std_prices, estimated_prices, learning_rate)
            tmp1 = formulas.calculate_tmp1(std_prices, estimated_prices, std_mileage, learning_rate)

            theta0, theta1 = formulas.new_thetas(theta0, theta1, tmp0, tmp1)
            i = i + 1

        theta1 = formulas.revert_theta1(theta1, price_std_dev, km_std_dev)
        theta0 = formulas.revert_theta0(theta0, theta1, price_std_dev, price_mean, km_mean)
        print(f"theta0={theta0}, theta1={theta1}")
        return (theta0, theta1)

    except FileNotFoundError:
        print("Error: file not found", file=sys.stderr)
        sys.exit(1)
    except ValueError as error:
        print(f"Error: {error}", file=sys.stderr)
        sys.exit(1)

if __name__ == '__main__':
    if (len(sys.argv) == 1):
        main(0.1, 1000, "data.csv")
    elif (len(sys.argv) == 4):
        if not is_float(sys.argv[1]) or not is_int(sys.argv[2]):
            print(f"Learning rate={sys.argv[1]} must be a float and Iterations={sys.argv[2]} must be an int")
        elif float(sys.argv[1]) <= 0 or float(sys.argv[2]) <= 0:
            print("The numeric data can't be negative or zero")
        else:
            main(float(sys.argv[1]), int(sys.argv[2]), sys.argv[3])
    else:
        print("Usage indications:\n" \
        "Default program -> python3 main.py\n" \
        "Parametrised program -> python3 main.py <learning_rate> <iterations> <filename>\n")