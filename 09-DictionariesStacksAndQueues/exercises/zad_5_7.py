from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

def hotel_list(hotels):
    return ",".join(hotel["name"] for hotel in hotels)


def avg_price(hotels):
    if not hotels:
        raise ValueError("Hotel list must not be empty")
    return round(sum(hotel["price"] for hotel in hotels) / len(hotels))

if __name__ == "__main__":
    hotels_in_Krakow = [{'name': 'Sky', 'price': 320.0}, {'name': 'Metropol', 'price': 480.0}, {'name': 'New Port', 'price': 420.0}, {'name': 'Aparthotel', 'price': 390.0}]
    hotels_in_Sopot = [{'name': 'Focus', 'price': 510.0}, {'name': 'Aqua', 'price': 345.0}, {'name': 'La Boutique', 'price': 390.0}, {'name': 'Marina', 'price': 410.0}]
    print("Hotels in Krakow:", hotel_list(hotels_in_Krakow))
    print("Average hotel price in Krakow:", avg_price(hotels_in_Krakow))
    print("Hotels in Sopot:", hotel_list(hotels_in_Sopot))
    print("Average hotel price in Sopot:", avg_price(hotels_in_Sopot))
    krakow_mean = sum(h["price"] for h in hotels_in_Krakow) / len(hotels_in_Krakow)
    sopot_mean = sum(h["price"] for h in hotels_in_Sopot) / len(hotels_in_Sopot)
    if krakow_mean < sopot_mean:
        print("Cheaper hotels in: Krakow")
    elif sopot_mean < krakow_mean:
        print("Cheaper hotels in: Sopot")
    else:
        print("Average hotel prices are equal")
