from bs4 import BeautifulSoup
import csv
import time
import requests
from pathlib import Path
headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/149.0.0.0 Safari/537.36"
}

def get_movie_info():
    movies = []

    for movie_num in range(0, 250, 25):
        url = f"https://movie.douban.com/top250?start={movie_num}&filter="
        print(f"Fetching page: {movie_num+1} - {movie_num+25}")
        content = requests.get(url, headers=headers).text
        soup = BeautifulSoup(content, "html.parser")
        all_movies = soup.find_all("div", class_="item")

        for movie in all_movies:
            title = movie.find("span", class_="title")
            rating = movie.find("span", class_="rating_num")
            link = movie.find("a").get("href")
            movies.append({
                "title": title.get_text(strip=True),
                "rating": rating.get_text(strip=True),
                "link": link
            })
            # you can choose printing the movie information here if you want to see it in the console
            # for movie in movies:
            #     print(f"Title: {movie['title']}, Rating: {movie['rating']}, Link: {movie['link']}") 
    return movies

def save_to_csv(movies):
    data_folder = Path("data")
    data_folder.mkdir(exist_ok=True)

    file_path = data_folder / "douban_top250.csv"

    with file_path.open(
        "w",
        newline="",
        encoding="utf-8-sig"
    ) as file:
        writer = csv.DictWriter(
            file,
            fieldnames=[
                "title",
                "rating",
                "link"
            ]
        )

        writer.writeheader()
        writer.writerows(movies)

    print(f"\nsucessfully saved to：{file_path}")
    print(f"totally save {len(movies)} films")

def main():
    movies = get_movie_info()
    save_to_csv(movies)
if __name__ == "__main__":
    main()