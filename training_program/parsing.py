import math

def read_data(path: str) -> tuple[list[float], list[float]]:
    mileage_list = []
    price_list = []
    with open(path, "r", encoding="utf-8") as file:
        header = next(file, None)
        if header != "km,price" and header != "km,price\n":
            raise ValueError("Header is not correct")
        
        for index, line in enumerate(file, start=2):
            line = line.strip()
            if not line:
                continue
            try:
                mileage, price = line.split(",")
                if not math.isfinite(float(mileage)) or not math.isfinite(float(price)):
                    raise ValueError()
                line = line.split(",")
                mileage_list.append(float(mileage))
                price_list.append(float(price))
            except (ValueError, IndexError) as error:
                raise ValueError(f"{path}, line {index}: invalid data") from error
                
    return mileage_list, price_list

