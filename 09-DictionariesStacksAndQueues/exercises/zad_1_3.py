from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent



if __name__ == "__main__":
    mobile = {"brand": "IPhone", "model": "18", "OS": "IOS",
              "storage_GB": 128, "screen_inches": 6.1, "has_5G": True}
    for key, value in mobile.items():
        print(f"{key} : {value}")
