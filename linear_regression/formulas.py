import math

def computeMeanStd(data: list[float]) -> tuple[float, float]:
    if not data:
        raise ValueError("no data rows found")
    
    mean = math.fsum(data) / len(data)
    variance = math.fsum((v - mean) ** 2 for v in data) / len(data)
    return mean, math.sqrt(variance)

def standardize(values: list[float], mean: float, stdDev: float) -> list[float]:
    return [(v - mean) / stdDev for v in values]

def revertTheta1(theta1: float, priceStdDev: float, kmStdDev: float) -> float:
    return ((theta1 * priceStdDev) / kmStdDev)

def revertTheta0(theta0: float, theta1: float, priceStdDev: float, priceMean: float, kmMean: float):
    return (priceMean + (theta0 * priceStdDev) - (theta1 * kmMean))

def estimatePrice(mileage: float, theta0: float, theta1: float) -> float:
    return ((mileage * theta1) + theta0)

def calculateMAE(realPrices: list[float], predictedPrices: list[float]) -> float:
    total = 0

    pricesTuple = zip(realPrices, predictedPrices)
    for real, predicted in pricesTuple:
        total += abs(predicted - real)

    mae = total / len(realPrices)
    return mae

def calculateTmp0(realPrices: list[float], predictedPrices: list[float], learningRate: float) -> float:
    total = 0

    pricesTuple = zip(realPrices, predictedPrices)
    for real, predicted in pricesTuple:
        total += predicted - real

    tmp0 = learningRate * (total / len(realPrices))
    return tmp0

def calculateTmp1(realPrices: list[float], predictedPrices: list[float], mileages: list[float], learningRate: float) -> float:
    total = 0

    globalTuple = zip(realPrices, predictedPrices, mileages)
    for real, predicted, mileage in globalTuple:
        total += (predicted - real) * mileage

    tmp1 = learningRate * (total / len(realPrices))
    return tmp1

def newThetas(theta0: float, theta1: float, tmp0: float, tmp1: float) -> tuple[float, float]: 
    theta0 = theta0 - tmp0
    theta1 = theta1 - tmp1
    return theta0, theta1

def calculateR2Score(realPrices: list, estimatedPrices: list, priceMean: float) -> float:    
    modelError = 0
    pricesTuple = zip(realPrices, estimatedPrices)
    for real, predicted in pricesTuple:
        modelError += (real - predicted) ** 2

    meanError = 0
    for price in realPrices:
        meanError += (price - priceMean) ** 2

    r2Score = 1 - (modelError / meanError)
    return r2Score
