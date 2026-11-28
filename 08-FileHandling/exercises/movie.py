from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent



if __name__ == "__main__":
    movie_title = "Inception"
    director = "Christopher Nolan"
    lead_actor = "Leonardo DiCaprio"
    file_name = BASE_DIR / "movie_details.txt"
    with open(file_name, "w", encoding="utf-8") as file:
        file.write(f"Movie Title: {movie_title}\n")
        file.write(f"Director: {director}\n")
        file.write(f"Lead Actor: {lead_actor}\n")
    print(f"Movie details have been written to {file_name.name}.")
