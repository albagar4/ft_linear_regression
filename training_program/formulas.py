import math

def compute_mean_std(data: list[float]) -> tuple[float, float]:
    if not data:
        raise ValueError("Cannot compute statistics of an empty list")
    
    mean = math.fsum(data) / len(data)
    variance = math.fsum((v - mean) ** 2 for v in data) / len(data)
    return mean, math.sqrt(variance)

def standardize(values: list[float], mean: float, std_dev: float) -> list[float]:
    return [(v - mean) / std_dev for v in values]

def revert_theta1(theta1: float, price_std_dev: float, km_std_dev: float) -> float:
    return ((theta1 * price_std_dev) / km_std_dev)

def revert_theta0(theta0: float, theta1: float, price_std_dev: float, price_mean: float, km_mean: float):
    return (price_mean + (theta0 * price_std_dev) - (theta1 * km_mean))

def estimate_price(mileage_list: list[float], theta0: float, theta1: float) -> list[float]:
    predicted_prices = []

    for mileage in mileage_list:
        predicted_prices.append((mileage * theta1) + theta0)

    return predicted_prices

def calculate_mae(real_prices: list[float], predicted_prices: list[float]) -> float:
    total = 0
    # Protect empty list and different sizes lists

    prices_tuple = zip(real_prices, predicted_prices)
    for real, predicted in prices_tuple:
        total += abs(predicted - real)

    mae = total / len(real_prices)
    return mae

def calculate_tmp0(real_prices: list[float], predicted_prices: list[float], learning_rate: float) -> float:
    total = 0

    prices_tuple = zip(real_prices, predicted_prices)
    for real, predicted in prices_tuple:
        total += predicted - real

    tmp0 = learning_rate * (total / len(real_prices))
    return tmp0

def calculate_tmp1(real_prices: list[float], predicted_prices: list[float], mileages: list[float], learning_rate: float) -> float:
    total = 0

    global_tuple = zip(real_prices, predicted_prices, mileages)
    for real, predicted, mileage in global_tuple:
        total += (predicted - real) * mileage

    tmp1 = learning_rate * (total / len(real_prices))
    return tmp1

def new_thetas(theta0: float, theta1: float, tmp0: float, tmp1: float) -> tuple[float, float]: 
    theta0 = theta0 - tmp0
    theta1 = theta1 - tmp1
    return theta0, theta1


