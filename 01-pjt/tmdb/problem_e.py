import json
from pathlib import Path
from pprint import pprint

def recent_movies(movies):
    title = []
    for i in range(len(movies)):
        id_json = open(current_dir/'data'/'movies'/ f'{str(movies[i]["id"])}.json', 'r', encoding="utf-8")
        id = json.load(id_json)
        if int(id["release_date"][0:4]) >= 2022:
            title.append(id["original_title"])
            
    return title


# 아래의 코드는 수정하지 않습니다.
if __name__ == '__main__':
    from pathlib import Path

    current_dir = Path(__file__).resolve().parent

    movies_json = open(current_dir / 'data' / 'movies.json', 'r', encoding='utf-8')
    movies = json.load(movies_json)

    print(recent_movies(movies))