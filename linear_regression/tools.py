def isFloat(element: str) -> bool:
    if element is None: 
        return False
    try:
        float(element)
        return True
    except ValueError:
        return False

def isInt(element: str) -> bool:
    if element is None: 
        return False
    try:
        int(element)
        return True
    except ValueError:
        return False

def identicalValues(mileage: list) -> bool:
    return len(set(mileage)) == 1