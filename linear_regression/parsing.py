import math
import linear_regression.tools as tools

def readData(path: str) -> tuple[list[float], list[float]]:
    mileageList = []
    pricesList = []

    with open(path, "r", encoding="utf-8") as file:
        header = next(file, None)
        if header is None or header.strip() != "km,price":
            raise ValueError(f"{path}: invalid header, expected 'km,price'")
        
        for index, line in enumerate(file, start=2):
            line = line.strip()
            if not line:
                continue
            values = line.split(",")
            if len(values) != 2:
                raise ValueError(f"{path}, line {index}: expected 2 columns 'km,price', got {len(values)}")
            try:
                mileage, price = float(values[0]), float(values[1])
            except ValueError as error:
                raise ValueError(f"{path}, line {index}: {error}") from None

            if not math.isfinite(mileage) or not math.isfinite(price):
                raise ValueError(f"{path}, line {index}: km and price must be finite numbers")
            if mileage < 0 or price < 0:
                raise ValueError(f"{path}, line {index}: km and price can't be negative")

            mileageList.append(mileage)
            pricesList.append(price)

    return mileageList, pricesList

def retrieveThetas() -> tuple[float, float]:
    try:
        with open("data/results.csv", "r", encoding="utf-8") as file:
            lines = file.read().splitlines()
            if len(lines) != 2 or lines[0] != "theta0,theta1":
                raise ValueError("data/results.csv: invalid format, run train.py again")
            theta0, theta1 = lines[1].split(",")

            if not tools.isFloat(theta0) or not tools.isFloat(theta1):
                raise ValueError("data/results.csv: thetas must be numbers, run train.py again")
            if not math.isfinite(float(theta0)) or not math.isfinite(float(theta1)):
                raise ValueError("data/results.csv: thetas must be finite numbers, run train.py again")
    except FileNotFoundError:
        return 0.0, 0.0

    return float(theta0), float(theta1)

def writeResults(theta0: float, theta1: float):
    with open("data/results.csv", "w", encoding="utf-8") as file:
        file.write("theta0,theta1\n")
        file.write(f"{theta0},{theta1}\n")
