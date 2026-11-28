from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent



if __name__ == "__main__":
    # Example population data for the exercise.
    countries = [{"name": "Poland", "population": 38000000},
                 {"name": "Germany", "population": 83000000},
                 {"name": "France", "population": 68000000},
                 {"name": "Japan", "population": 125000000},
                 {"name": "Canada", "population": 38000000}]
    print(f"{'COUNTRY':10} POPULATION")
    for country in countries:
        print(f"{country['name']:10} {country['population']}")
